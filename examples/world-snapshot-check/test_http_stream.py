import io
import unittest
from unittest.mock import patch

import check
from http_stream import ReconnectingStream
from test_check import blob, snapshot


class Response(io.BytesIO):
    status = 200

    def __init__(self, data, etag='"v1"', fail_at=None):
        super().__init__(data)
        self.headers = {"ETag": etag}
        self.fail_at = fail_at

    def read(self, size):
        if self.fail_at is not None:
            remaining = self.fail_at - self.tell()
            if remaining <= 0:
                raise OSError("connection lost")
            size = min(size, remaining)
        return super().read(size)


class StreamTests(unittest.TestCase):
    def setUp(self):
        self.files = [("level.dat", b"level" * 80)]
        self.raw = snapshot(self.files)
        self.manifest = {name: blob(data) for name, data in self.files}
        self.sleep = patch("http_stream.time.sleep")
        self.sleep.start()
        self.addCleanup(self.sleep.stop)

    def verify(self, responses):
        with patch("http_stream.urllib.request.urlopen", side_effect=responses):
            with ReconnectingStream("https://example.test/archive", 1024) as source:
                return check.verify(source, self.manifest, source.finish)

    def test_reconnect_replays_and_verifies_prefix(self):
        self.assertEqual(self.verify([Response(self.raw, fail_at=30), Response(self.raw)])["files"], 1)

    def test_changed_etag_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "response changed"):
            self.verify([Response(self.raw, fail_at=30), Response(self.raw, etag='"v2"')])

    def test_changed_prefix_with_same_etag_is_rejected(self):
        changed = bytes([self.raw[0] ^ 1]) + self.raw[1:]
        with self.assertRaisesRegex(ValueError, "prefix changed"):
            self.verify([Response(self.raw, fail_at=30), Response(changed)])

    def test_truncated_and_trailing_data_are_rejected(self):
        with self.assertRaises(OSError):
            self.verify([Response(self.raw[:-1]) for _ in range(6)])
        with self.assertRaisesRegex(check.Invalid, "trailing"):
            self.verify([Response(self.raw + b"x")])

    def test_missing_etag_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "lacks an ETag"):
            self.verify([Response(self.raw, etag=None)])

    def test_guard_pauses_without_restarting_replay(self):
        class ShortResponse(Response):
            def read(self, size):
                return super().read(min(size, 5))

        first = Response(self.raw, fail_at=30)
        replay = ShortResponse(self.raw)
        paused = False

        def ready():
            nonlocal paused
            if replay.tell() >= 10 and not paused:
                paused = True
                return False
            return True

        with patch("http_stream.urllib.request.urlopen", side_effect=[first, replay]) as connect:
            with ReconnectingStream("https://example.test/archive", 1024, ready, 0) as source:
                self.assertEqual(check.verify(source, self.manifest, source.finish)["files"], 1)
        self.assertTrue(paused)
        self.assertEqual(connect.call_count, 2)

    def test_guard_rechecks_before_reading(self):
        response = Response(self.raw)
        ready = iter([False, True, True])
        with patch("http_stream.urllib.request.urlopen", return_value=response) as connect:
            with ReconnectingStream("https://example.test/archive", 1024, lambda: next(ready), 30) as source:
                self.assertEqual(source.read(1), self.raw[:1])
        self.assertEqual(connect.call_count, 1)


if __name__ == "__main__":
    unittest.main()
