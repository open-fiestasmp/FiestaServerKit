#!/usr/bin/env python3
"""Reject snapshots that might omit tiered regions or read through a mount."""

import argparse
import os
import re
import sys
from pathlib import Path


ACCESS_MARKER = re.compile(r"r\.-?\d+\.-?\d+\.touch")


def mount_paths(mountinfo: str) -> dict[Path, str]:
    def unescape(value: str) -> str:
        return re.sub(r"\\([0-7]{3})", lambda match: chr(int(match[1], 8)), value)

    paths = {}
    for line in mountinfo.splitlines():
        fields, filesystem = line.split(" - ", 1)
        paths[Path(unescape(fields.split()[4]))] = filesystem.split()[0]
    return paths


def check_worlds(roots: list[Path], mounts: dict[Path, str]) -> None:
    def failed(error: OSError) -> None:
        raise error

    for root in roots:
        if not root.is_absolute() or root.resolve(strict=True) != root or not root.is_dir():
            raise ValueError("world root is missing or linked")
        if any(mount == root or root in mount.parents or
               (mount in root.parents and (kind == "fuse" or kind.startswith("fuse.")))
               for mount, kind in mounts.items()):
            raise ValueError("world contains a mount; a tier-aware export is required")
        for directory, dirs, files in os.walk(root, onerror=failed, followlinks=False):
            directory = Path(directory)
            if any((directory / name).is_symlink() for name in dirs + files):
                raise ValueError("world contains a symlink")
            if directory.name != ".world-tier":
                continue
            if files or any(name != "access" for name in dirs):
                raise ValueError("world has tier state; a tier-aware export is required")
            if "access" in dirs:
                access = directory / "access"
                for entry in access.iterdir():
                    if entry.is_symlink() or not entry.is_file() or not ACCESS_MARKER.fullmatch(entry.name):
                        raise ValueError("world has unrecognized tier state")
            dirs.clear()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("worlds", nargs="+", type=Path, help="absolute world directories")
    args = parser.parse_args()
    try:
        mounts = mount_paths(Path("/proc/self/mountinfo").read_text())
        check_worlds(args.worlds, mounts)
    except (OSError, ValueError, IndexError) as exc:
        print(f"World-tier backup preflight failed: {exc}", file=sys.stderr)
        sys.exit(1)
