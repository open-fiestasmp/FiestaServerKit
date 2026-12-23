#!/usr/bin/env python3
"""Stop a Minecraft service cleanly when its storage runs low."""

import argparse
import os
import re
import subprocess
import time


MIB = 1024**2


def available_bytes(path):
    info = os.statvfs(path)
    return info.f_bavail * info.f_frsize


def service_state(service):
    result = subprocess.run(
        ["/usr/bin/systemctl", "show", "--property=ActiveState", "--value", "--", service],
        capture_output=True, text=True, timeout=10, check=True,
    )
    return result.stdout.strip()


def stop_service(service):
    subprocess.run(["/usr/bin/systemctl", "stop", "--", service], timeout=210, check=True)


def monitor(path, service, threshold, interval):
    while True:
        try:
            free = available_bytes(path)
            if free <= threshold and service_state(service) in ("active", "activating", "reloading"):
                print("Storage reserve reached, stopping " + service, flush=True)
                stop_service(service)
        except (OSError, subprocess.SubprocessError) as exc:
            print("Storage check failed:", type(exc).__name__, flush=True)
        time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", default="/")
    parser.add_argument("--service", required=True)
    parser.add_argument("--stop-mib", type=int, default=1536)
    parser.add_argument("--start-mib", type=int, default=3072)
    parser.add_argument("--interval", type=float, default=5)
    parser.add_argument("--check-start", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_.@:-]+\.service", args.service) or args.service.startswith("-"):
        parser.error("invalid service name")
    if args.stop_mib < 512 or args.start_mib < args.stop_mib + 512 or args.interval <= 0:
        parser.error("invalid storage thresholds or interval")
    if args.check_start:
        if available_bytes(args.path) <= args.start_mib * MIB:
            parser.exit(1, "Insufficient storage to start safely.\n")
        return
    monitor(args.path, args.service, args.stop_mib * MIB, args.interval)


if __name__ == "__main__":
    main()
