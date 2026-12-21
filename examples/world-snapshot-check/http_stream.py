"""Read an HTTP archive with bounded retries and verified prefix replay."""

import hashlib
import http.client
import time
import urllib.error
import urllib.request

BLOCK = 256 * 1024
ATTEMPTS = 6


class ReconnectingStream:
    def __init__(self, url, rate, ready=None, guard_interval=30):
        if rate <= 0:
            raise ValueError("rate must be positive")
        if guard_interval < 0:
            raise ValueError("guard interval must not be negative")
        self.url = url
        self.rate = rate
        self.ready = ready
        self.guard_interval = guard_interval
        self.next_check = 0
        self.response = None
        self.etag = None
        self.offset = 0
        self.digest = hashlib.sha256()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    def close(self):
        if self.response is not None:
            self.response.close()
            self.response = None

    def _wait_ready(self):
        if self.ready is None or time.monotonic() < self.next_check:
            return
        # Keep the response open while paused so a resource guard does not
        # force a full prefix replay. Network failures still trigger replay.
        while not self.ready():
            time.sleep(30)
        self.next_check = time.monotonic() + self.guard_interval

    def _connect(self):
        self._wait_ready()
        request = urllib.request.Request(self.url, headers={"Accept-Encoding": "identity"})
        response = urllib.request.urlopen(request, timeout=60)
        etag = response.headers.get("ETag")
        if (response.status != 200 or not etag
                or response.headers.get("Content-Encoding", "identity") != "identity"
                or (self.etag is not None and etag != self.etag)):
            response.close()
            raise ValueError("archive response changed or lacks an ETag")
        self.etag = etag
        self.response = response
        # GitHub's archive endpoint may ignore Range. Replay the consumed bytes
        # and verify them before accepting any new data.
        replay = hashlib.sha256()
        remaining = self.offset
        while remaining:
            self._wait_ready()
            block = response.read(min(BLOCK, remaining))
            if not block:
                raise OSError("truncated archive replay")
            time.sleep(len(block) / self.rate)
            replay.update(block)
            remaining -= len(block)
        if replay.digest() != self.digest.digest():
            self.close()
            raise ValueError("archive prefix changed")

    def _read(self, size, allow_eof):
        for attempt in range(ATTEMPTS):
            try:
                self._wait_ready()
                if self.response is None:
                    self._connect()
                block = self.response.read(min(size, BLOCK))
                if not block:
                    if allow_eof:
                        return b""
                    raise OSError("unexpected archive end")
                time.sleep(len(block) / self.rate)
                self.digest.update(block)
                self.offset += len(block)
                return block
            except (OSError, urllib.error.URLError, http.client.HTTPException) as exc:
                self.close()
                if attempt == ATTEMPTS - 1:
                    raise OSError("archive connection failed repeatedly") from exc
                time.sleep(min(30, 2 ** attempt))

    def read(self, size):
        if size < 0:
            raise ValueError("bounded reads required")
        return self._read(size, False) if size else b""

    def finish(self):
        return self._read(1, True)
