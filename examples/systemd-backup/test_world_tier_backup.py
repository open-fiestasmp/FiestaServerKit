import importlib.util
import tempfile
import unittest
from pathlib import Path


spec = importlib.util.spec_from_file_location(
    "world_tier_backup", Path(__file__).with_name("check-world-tier-backup.py")
)
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


class TierBackupGuardTests(unittest.TestCase):
    def test_local_world_with_access_markers(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "world"
            access = root / "DIM-1/.world-tier/access"
            access.mkdir(parents=True)
            (access / "r.-1.2.touch").write_text("123")
            guard.check_worlds([root], {})

    def test_remote_marker_or_unrecognized_state_blocks_capture(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "world"
            tier = root / ".world-tier"
            (tier / "remote").mkdir(parents=True)
            with self.assertRaisesRegex(ValueError, "tier state"):
                guard.check_worlds([root], {})
            (tier / "remote").rmdir()
            (tier / "access").mkdir()
            (tier / "access/unrecognized").write_text("fixture")
            with self.assertRaisesRegex(ValueError, "unrecognized"):
                guard.check_worlds([root], {})

    def test_mount_and_symlink_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "world"
            root.mkdir()
            with self.assertRaisesRegex(ValueError, "mount"):
                guard.check_worlds([root], {root / "region": "fuse.test"})
            with self.assertRaisesRegex(ValueError, "mount"):
                guard.check_worlds([root], {root.parent: "fuse.test"})
            (root / "linked").symlink_to(Path(temporary), target_is_directory=True)
            with self.assertRaisesRegex(ValueError, "symlink"):
                guard.check_worlds([root], {})

    def test_mountinfo_escapes_spaces(self):
        self.assertEqual(guard.mount_paths("25 1 0:2 / /some\\040path rw - fuse.test test rw\n"),
                         {Path("/some path"): "fuse.test"})


if __name__ == "__main__":
    unittest.main()
