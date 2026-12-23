import hashlib
import io
import struct
import unittest
import warnings
import zipfile
from unittest.mock import patch

import check


def blob(data):
    return len(data), hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def snapshot(files, compression=zipfile.ZIP_DEFLATED):
    output = io.BytesIO()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        with zipfile.ZipFile(output, "w", compression=compression) as archive:
            archive.writestr("world/", b"")
            archive.writestr("world/region/", b"")
            for name, data in files:
                archive.writestr("world/" + name, data)
    return output.getvalue()


class ShortReads(io.BytesIO):
    def read(self, size=-1):
        return super().read(min(size, 13) if size >= 0 else 13)


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.files = [("region/r.0.0.mca", b"chunk" * 3000), ("level.dat", b"level" * 80)]
        self.manifest = {name: blob(data) for name, data in self.files}

    def test_stored_and_deflated_with_short_reads(self):
        for method in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
            with self.subTest(method=method):
                raw = snapshot(self.files, method)
                result = check.verify(ShortReads(raw), self.manifest)
                self.assertEqual(result, {"files": 2, "entries": 4, "archive_bytes": len(raw)})

    def test_zip64_end_and_local_headers(self):
        with patch.object(zipfile, "ZIP64_LIMIT", 100), patch.object(zipfile, "ZIP_FILECOUNT_LIMIT", 2):
            raw = snapshot(self.files)
        self.assertIn(check.END64, raw)
        self.assertEqual(check.verify(io.BytesIO(raw), self.manifest)["files"], 2)

    def test_wrong_manifest_or_incomplete_archive(self):
        raw = snapshot(self.files)
        for manifest in ({}, {"level.dat": self.manifest["level.dat"]},
                         {**self.manifest, "missing.dat": blob(b"")},
                         {**self.manifest, "level.dat": blob(b"x" * 400)}):
            with self.subTest(manifest=manifest), self.assertRaises(check.Invalid):
                check.verify(io.BytesIO(raw), manifest)

    def test_truncated_and_trailing_data(self):
        raw = snapshot(self.files)
        for bad in (raw[:-1], raw[:-50], raw[:20], raw + b"extra"):
            with self.subTest(size=len(bad)), self.assertRaises(check.Invalid):
                check.verify(io.BytesIO(bad), self.manifest)

    def test_local_payload_and_central_crc_corruption(self):
        raw = snapshot(self.files, zipfile.ZIP_STORED)
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            info = archive.getinfo("world/level.dat")
        name_len, extra_len = struct.unpack_from("<HH", raw, info.header_offset + 26)
        payload = info.header_offset + 30 + name_len + extra_len
        central = raw.index(check.CENTRAL)
        for position in (payload, central + 16):
            bad = bytearray(raw)
            bad[position] ^= 1
            with self.subTest(position=position), self.assertRaises(check.Invalid):
                check.verify(io.BytesIO(bad), self.manifest)

    def test_duplicate_and_unsafe_paths(self):
        for files in (self.files + [self.files[0]], [("../escape", b"x")], [("a\\b", b"x")]):
            with self.subTest(files=files), self.assertRaises(check.Invalid):
                check.verify(io.BytesIO(snapshot(files)), self.manifest)

    def test_unsupported_data_descriptor(self):
        raw = bytearray(snapshot(self.files))
        struct.pack_into("<H", raw, 6, 8)
        with self.assertRaises(check.Invalid):
            check.verify(io.BytesIO(raw), self.manifest)

    def test_file_cannot_also_be_a_directory(self):
        files = [("a", b"file"), ("a/child", b"child")]
        manifest = {name: blob(data) for name, data in files}
        for order in (files, list(reversed(files))):
            with self.subTest(order=order), self.assertRaises(check.Invalid):
                check.verify(io.BytesIO(snapshot(order)), manifest)


if __name__ == "__main__":
    unittest.main()
