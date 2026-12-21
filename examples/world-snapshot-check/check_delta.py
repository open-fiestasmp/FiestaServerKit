#!/usr/bin/env python3
"""Verify changed Git blobs between two pinned world snapshots."""

import argparse
import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import threading
import time

import check


def resolve(repo, tag):
    base = f"repos/{repo}/git"
    ref = check.github(f"{base}/ref/tags/{tag}")["object"]
    for _ in range(8):
        if ref["type"] != "tag":
            break
        ref = check.github(f"{base}/tags/{ref['sha']}")["object"]
    if ref["type"] != "commit":
        raise check.Invalid("tag does not resolve to a commit")
    return ref["sha"]


def changes(before, after):
    changed = {name: value for name, value in after.items() if before.get(name) != value}
    removed = before.keys() - after.keys()
    return changed, removed


def verify_blob(repo, size, sha, rate_bytes=0, stopped=None):
    command = ["gh", "api", "--method", "GET", "-H", "Accept: application/vnd.github.raw+json",
               f"repos/{repo}/git/blobs/{sha}"]
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    timeout = threading.Timer(120 + (size / rate_bytes if rate_bytes else 0), process.kill)
    timeout.start()
    digest = hashlib.sha1(f"blob {size}\0".encode())
    count = 0
    started = time.monotonic()
    try:
        with process.stdout:
            while block := process.stdout.read(256 * 1024):
                if stopped and stopped.is_set():
                    raise InterruptedError("verification stopped")
                count += len(block)
                if count > size:
                    raise check.Invalid("Git blob exceeds its declared size")
                digest.update(block)
                if rate_bytes:
                    delay = count / rate_bytes - (time.monotonic() - started)
                    if delay > 0:
                        time.sleep(delay)
        if process.wait() != 0:
            raise OSError("GitHub blob download failed")
        if count != size or digest.hexdigest() != sha:
            raise check.Invalid("Git blob does not match its tree")
    finally:
        timeout.cancel()
        if process.poll() is None:
            process.kill()
            process.wait()


def read_checkpoint(path, identity, allowed):
    if not path.exists():
        return set()
    data = json.loads(path.read_text())
    if not isinstance(data, dict) or data.get("snapshot") != identity:
        raise check.Invalid("checkpoint belongs to a different snapshot")
    verified = data.get("verified_blobs")
    if not isinstance(verified, list) or any(not isinstance(sha, str) for sha in verified):
        raise check.Invalid("invalid checkpoint")
    if len(set(verified)) != len(verified) or not set(verified) <= allowed:
        raise check.Invalid("checkpoint contains unknown blobs")
    return set(verified)


def write_checkpoint(path, identity, verified):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            json.dump({"snapshot": identity, "verified_blobs": sorted(verified)}, stream)
            stream.flush()
            os.fsync(stream.fileno())
        except BaseException:
            temp.unlink(missing_ok=True)
            raise
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def verify_delta(repo, base_tag, base_commit, tag, workers, checkpoint=None, rate_mib=8):
    old, before = check.get_manifest(repo, base_tag)
    new, after = check.get_manifest(repo, tag)
    if old != base_commit:
        raise check.Invalid("base tag differs from the pinned verified commit")
    changed, removed = changes(before, after)
    blobs = {(size, sha) for size, sha in changed.values()}
    identity = {"repo": repo, "base_tag": base_tag, "base_commit": old, "tag": tag, "commit": new}
    verified = read_checkpoint(checkpoint, identity, {sha for _, sha in blobs}) if checkpoint else set()
    rate_bytes = rate_mib * 1024 * 1024 // workers
    stopped = threading.Event()

    def verify(item):
        size, sha = item
        for attempt in range(3):
            try:
                verify_blob(repo, size, sha, rate_bytes, stopped)
                return
            except InterruptedError:
                raise
            except OSError:
                if attempt == 2:
                    raise
                time.sleep(2 ** attempt)

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        pending = {pool.submit(verify, blob): blob[1] for blob in blobs if blob[1] not in verified}
        try:
            for future in concurrent.futures.as_completed(pending):
                future.result()
                verified.add(pending[future])
                if checkpoint and len(verified) % 25 == 0:
                    write_checkpoint(checkpoint, identity, verified)
        except BaseException:
            stopped.set()
            for future in pending:
                future.cancel()
            raise
        finally:
            if checkpoint:
                write_checkpoint(checkpoint, identity, verified)
    if resolve(repo, base_tag) != old or resolve(repo, tag) != new:
        raise check.Invalid("snapshot tag changed during verification")
    return {"repo": repo, "base_commit": old, "commit": new, "tag": tag,
            "unchanged_files": len(after) - len(changed), "changed_files": len(changed),
            "removed_files": len(removed), "verified_blobs": len(blobs), "zip_crc_checked": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo")
    parser.add_argument("base_tag")
    parser.add_argument("tag")
    parser.add_argument("--base-commit", required=True, help="commit from the earlier full verification")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--rate-mib", type=int, default=8, help="aggregate download rate in MiB/s")
    parser.add_argument("--checkpoint", type=Path, help="local progress file for resuming verification")
    args = parser.parse_args()
    if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repo)
            or not all(re.fullmatch(r"[A-Za-z0-9_.-]+", tag) for tag in (args.base_tag, args.tag))
            or not re.fullmatch(r"[0-9a-f]{40}", args.base_commit) or not 1 <= args.workers <= 8
            or args.rate_mib < 1):
        parser.error("invalid repository, tag, commit, worker count or rate")
    print(json.dumps(verify_delta(args.repo, args.base_tag, args.base_commit, args.tag, args.workers,
                                  args.checkpoint, args.rate_mib), sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (check.Invalid, OSError, subprocess.SubprocessError, KeyError, ValueError) as exc:
        print(f"Delta verification failed: {exc}", file=sys.stderr)
        sys.exit(1)
