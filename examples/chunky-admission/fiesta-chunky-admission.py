#!/usr/bin/env python3
import argparse
import fcntl
import os
import stat
import sys
from pathlib import Path


def open_gate_lock(state: Path) -> int:
    lock_path = state.with_name(state.name + ".lock")
    flags = os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW
    fd = os.open(lock_path, flags, 0o640)
    if not stat.S_ISREG(os.fstat(fd).st_mode):
        os.close(fd)
        raise RuntimeError(f"gate lock is not a regular file: {lock_path}")
    fcntl.lockf(fd, fcntl.LOCK_EX)
    return fd


def sync_directory(path: Path) -> None:
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def hold(state: Path, reason: str) -> None:
    fd = os.open(state, os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW, 0o640)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise RuntimeError(f"hold marker is not a standalone regular file: {state}")
        payload = (reason[:512].replace("\n", " ") + "\n").encode("utf-8")
        os.ftruncate(fd, 0)
        with os.fdopen(fd, "wb", closefd=False) as marker:
            marker.write(payload)
            marker.flush()
            os.fsync(marker.fileno())
    finally:
        os.close(fd)
    sync_directory(state.parent)


def release(state: Path) -> None:
    try:
        info = state.lstat()
    except FileNotFoundError:
        return
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise RuntimeError(f"refusing to remove a non-regular or linked marker: {state}")
    state.unlink()
    sync_directory(state.parent)


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage a Fiesta Chunky task-admission hold.")
    commands = parser.add_subparsers(dest="command", required=True)
    hold_parser = commands.add_parser("hold")
    hold_parser.add_argument("state", type=Path)
    hold_parser.add_argument("--reason", default="operator hold")
    release_parser = commands.add_parser("release")
    release_parser.add_argument("state", type=Path)
    status_parser = commands.add_parser("status")
    status_parser.add_argument("state", type=Path)
    args = parser.parse_args()

    state = Path(os.path.abspath(args.state))
    try:
        state.parent.mkdir(parents=True, exist_ok=True, mode=0o750)
        lock_fd = open_gate_lock(state)
        try:
            if args.command == "hold":
                hold(state, args.reason)
                print("Chunky task admission held.")
            elif args.command == "release":
                release(state)
                print("Chunky task admission released.")
            else:
                try:
                    info = state.lstat()
                    held = stat.S_ISREG(info.st_mode)
                    print("held" if held else "held (unsafe marker type)")
                    return 0 if held else 2
                except FileNotFoundError:
                    print("released")
        finally:
            fcntl.lockf(lock_fd, fcntl.LOCK_UN)
            os.close(lock_fd)
    except (OSError, RuntimeError) as exc:
        print(f"admission marker unchanged or unsafe: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
