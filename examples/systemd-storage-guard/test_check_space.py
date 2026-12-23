import importlib.util
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch


spec = importlib.util.spec_from_file_location("guard", Path(__file__).with_name("check-space.py"))
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


class StorageGuardTests(unittest.TestCase):
    def test_stops_only_active_service_below_threshold(self):
        with patch.object(guard, "available_bytes", side_effect=[101, 100, 99]), \
             patch.object(guard, "service_state", side_effect=["active", "inactive"]), \
             patch.object(guard, "stop_service") as stop, \
             patch.object(guard.time, "sleep", side_effect=[None, None, KeyboardInterrupt]):
            with self.assertRaises(KeyboardInterrupt):
                guard.monitor("/", "minecraft.service", 100, 5)
            stop.assert_called_once_with("minecraft.service")

    def test_retries_failed_stop(self):
        with patch.object(guard, "available_bytes", return_value=100), \
             patch.object(guard, "service_state", return_value="active"), \
             patch.object(guard, "stop_service", side_effect=[subprocess.TimeoutExpired("stop", 1), None]) as stop, \
             patch.object(guard.time, "sleep", side_effect=[None, KeyboardInterrupt]):
            with self.assertRaises(KeyboardInterrupt):
                guard.monitor("/", "minecraft.service", 100, 5)
            self.assertEqual(stop.call_count, 2)

    def test_start_check_rejects_low_space(self):
        args = ["check-space.py", "--service", "minecraft.service", "--check-start"]
        with patch("sys.argv", args), patch.object(guard, "available_bytes", return_value=3072 * guard.MIB):
            with self.assertRaises(SystemExit) as result:
                guard.main()
            self.assertEqual(result.exception.code, 1)
        with patch("sys.argv", args), patch.object(guard, "available_bytes", return_value=3073 * guard.MIB):
            guard.main()

    def test_invalid_service_name_is_rejected(self):
        with patch("sys.argv", ["check-space.py", "--service", "--all", "--check-start"]):
            with self.assertRaises(SystemExit):
                guard.main()


if __name__ == "__main__":
    unittest.main()
