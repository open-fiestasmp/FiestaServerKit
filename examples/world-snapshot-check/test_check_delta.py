import hashlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import check_delta as delta


class DeltaTests(unittest.TestCase):
    def test_blob_content_and_process_status(self):
        data = b"world file"
        sha = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
        for payload, code, error in ((data, 0, None), (b"bad", 0, delta.check.Invalid), (data, 1, OSError)):
            with self.subTest(payload=payload, code=code), patch.object(delta.subprocess, "Popen") as popen:
                process = popen.return_value
                process.stdout = io.BytesIO(payload)
                process.wait.return_value = code
                process.poll.return_value = code
                if error:
                    with self.assertRaises(error):
                        delta.verify_blob("owner/repo", len(data), sha)
                else:
                    delta.verify_blob("owner/repo", len(data), sha)

    def test_changes_include_new_modified_and_removed_files(self):
        before = {"same": (1, "a"), "changed": (2, "b"), "removed": (3, "c")}
        after = {"same": (1, "a"), "changed": (2, "d"), "new": (4, "e")}
        changed, removed = delta.changes(before, after)
        self.assertEqual(changed, {"changed": (2, "d"), "new": (4, "e")})
        self.assertEqual(removed, {"removed"})

    def test_base_commit_must_be_pinned(self):
        with patch.object(delta.check, "get_manifest", side_effect=[("old", {}), ("new", {})]):
            with self.assertRaisesRegex(delta.check.Invalid, "pinned"):
                delta.verify_delta("owner/repo", "base", "wrong", "next", 1)

    def test_duplicate_blobs_are_downloaded_once_and_tags_rechecked(self):
        manifests = [("old", {"unchanged": (1, "a")}),
                     ("new", {"unchanged": (1, "a"), "one": (2, "b"), "two": (2, "b")})]
        with patch.object(delta.check, "get_manifest", side_effect=manifests), \
             patch.object(delta, "verify_blob") as verify, \
             patch.object(delta, "resolve", side_effect=["old", "new"]):
            result = delta.verify_delta("owner/repo", "base", "old", "next", 2)
        verify.assert_called_once()
        self.assertEqual(verify.call_args.args[:3], ("owner/repo", 2, "b"))
        self.assertEqual(result["changed_files"], 2)
        self.assertFalse(result["zip_crc_checked"])

    def test_tag_change_rejected(self):
        with patch.object(delta.check, "get_manifest", side_effect=[("old", {}), ("new", {})]), \
             patch.object(delta, "resolve", side_effect=["old", "changed"]):
            with self.assertRaisesRegex(delta.check.Invalid, "tag changed"):
                delta.verify_delta("owner/repo", "base", "old", "next", 1)

    def test_checkpoint_resumes_only_matching_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            checkpoint = Path(directory) / "progress.json"
            identity = {"repo": "owner/repo", "commit": "new"}
            delta.write_checkpoint(checkpoint, identity, {"a"})
            self.assertEqual(delta.read_checkpoint(checkpoint, identity, {"a", "b"}), {"a"})
            with self.assertRaisesRegex(delta.check.Invalid, "different snapshot"):
                delta.read_checkpoint(checkpoint, {"commit": "other"}, {"a"})
            with self.assertRaisesRegex(delta.check.Invalid, "unknown blobs"):
                delta.read_checkpoint(checkpoint, identity, {"b"})

    def test_resume_skips_verified_blobs(self):
        manifests = [("old", {"same": (1, "a")}),
                     ("new", {"same": (1, "a"), "one": (2, "b"), "two": (3, "c")})]
        identity = {"repo": "owner/repo", "base_tag": "base", "base_commit": "old",
                    "tag": "next", "commit": "new"}
        with tempfile.TemporaryDirectory() as directory:
            checkpoint = Path(directory) / "progress.json"
            delta.write_checkpoint(checkpoint, identity, {"b"})
            with patch.object(delta.check, "get_manifest", side_effect=manifests), \
                 patch.object(delta, "verify_blob") as verify, \
                 patch.object(delta, "resolve", side_effect=["old", "new"]):
                result = delta.verify_delta("owner/repo", "base", "old", "next", 2, checkpoint)
            verify.assert_called_once()
            self.assertEqual(verify.call_args.args[:3], ("owner/repo", 3, "c"))
            self.assertEqual(delta.read_checkpoint(checkpoint, identity, {"b", "c"}), {"b", "c"})
            self.assertEqual(result["verified_blobs"], 2)


if __name__ == "__main__":
    unittest.main()
