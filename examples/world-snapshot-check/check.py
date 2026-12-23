#!/usr/bin/env python3
"""Verify a GitHub world snapshot without extracting it to disk."""

import argparse
import hashlib
import json
import re
import struct
import subprocess
import sys
import time
import zlib

CHUNK = 256 * 1024
LOCAL = b"PK\x03\x04"
CENTRAL = b"PK\x01\x02"
END = b"PK\x05\x06"
END64 = b"PK\x06\x06"
LOCATOR64 = b"PK\x06\x07"


class Invalid(ValueError):
    pass


class Reader:
    def __init__(self, source):
        self.source = source
        self.offset = 0
        self.reported = time.monotonic()

    def read(self, size):
        chunks = []
        remaining = size
        while remaining:
            data = self.source.read(remaining)
            if not data:
                raise Invalid("truncated ZIP")
            self.offset += len(data)
            remaining -= len(data)
            chunks.append(data)
        now = time.monotonic()
        if now - self.reported >= 60:
            print(f"Read {self.offset // (1024 * 1024)} MiB of archive", file=sys.stderr, flush=True)
            self.reported = now
        return b"".join(chunks)

    def unpack(self, fmt):
        return struct.unpack(fmt, self.read(struct.calcsize(fmt)))


def safe_name(name):
    parts = name.removesuffix("/").split("/")
    if not parts or any(part in ("", ".", "..") for part in parts) or "\\" in name or any(ord(c) < 32 for c in name):
        raise Invalid("unsafe archive path")
    return parts


def zip64_values(extra, size, compressed, offset=0, disk=0):
    needed = (size == 0xffffffff, compressed == 0xffffffff, offset == 0xffffffff, disk == 0xffff)
    if not any(needed):
        return size, compressed, offset, disk
    pos = 0
    while pos + 4 <= len(extra):
        kind, length = struct.unpack_from("<HH", extra, pos)
        pos += 4
        value = extra[pos:pos + length]
        if len(value) != length:
            raise Invalid("truncated ZIP extra field")
        pos += length
        if kind != 1:
            continue
        result = [size, compressed, offset, disk]
        cursor = 0
        for index, required in enumerate(needed):
            if required:
                fmt = "<L" if index == 3 else "<Q"
                width = struct.calcsize(fmt)
                if cursor + width > len(value):
                    raise Invalid("truncated ZIP64 extra field")
                result[index] = struct.unpack_from(fmt, value, cursor)[0]
                cursor += width
        return tuple(result)
    raise Invalid("missing ZIP64 extra field")


def decode_name(raw, flags):
    return raw.decode("utf-8" if flags & 0x800 else "cp437")


def check_payload(reader, method, compressed, expected_size, expected_sha):
    digest = hashlib.sha1(f"blob {expected_size}\0".encode()) if expected_sha else None
    inflater = zlib.decompressobj(-15) if method == 8 else None
    size = crc = 0

    def consume(data):
        nonlocal size, crc
        size += len(data)
        if size > expected_size:
            raise Invalid("ZIP entry exceeds expected size")
        crc = zlib.crc32(data, crc)
        if digest:
            digest.update(data)

    remaining = compressed
    while remaining:
        data = reader.read(min(CHUNK, remaining))
        remaining -= len(data)
        if not inflater:
            consume(data)
            continue
        while True:
            output = inflater.decompress(data, CHUNK)
            consume(output)
            if inflater.unused_data:
                raise Invalid("trailing compressed entry data")
            data = inflater.unconsumed_tail
            if not data and len(output) < CHUNK:
                break
        if inflater.eof and remaining:
            raise Invalid("compressed entry ended early")
    if inflater and (not inflater.eof or inflater.unused_data or inflater.unconsumed_tail):
        raise Invalid("incomplete compressed entry")
    if size != expected_size or (digest and digest.hexdigest() != expected_sha):
        raise Invalid("ZIP entry differs from the Git blob")
    return crc


def verify(source, manifest, end_of_stream=None):
    reader = Reader(source)
    entries, found = {}, set()
    paths = {}
    root = None
    signature = reader.read(4)
    while signature == LOCAL:
        offset = reader.offset - 4
        _, flags, method, _, _, crc, compressed, size, name_len, extra_len = reader.unpack("<5H3L2H")
        if method not in (0, 8) or flags & ~(0x800 | (6 if method == 8 else 0)):
            raise Invalid("unsupported ZIP method or flags, including data descriptors")
        raw_name = reader.read(name_len)
        extra = reader.read(extra_len)
        size, compressed, _, _ = zip64_values(extra, size, compressed)
        name = decode_name(raw_name, flags)
        parts = safe_name(name)
        root = root or parts[0]
        if parts[0] != root or name in entries:
            raise Invalid("multiple roots or duplicate ZIP entry")
        directory = name.endswith("/")
        normalized = name.removesuffix("/")
        if normalized in paths:
            raise Invalid("ZIP file and directory paths collide")
        for index in range(1, len(parts)):
            if paths.get("/".join(parts[:index])) is False:
                raise Invalid("ZIP file is used as a directory")
        paths[normalized] = directory
        if directory:
            if size:
                raise Invalid("nonempty directory entry")
            expected_size, expected_sha = 0, None
        else:
            relative = "/".join(parts[1:])
            if not relative or relative not in manifest:
                raise Invalid("ZIP contains a file absent from the Git tree")
            expected_size, expected_sha = manifest[relative]
            found.add(relative)
        if size != expected_size or (method == 0 and compressed != size):
            raise Invalid("ZIP entry size differs from the Git tree")
        if check_payload(reader, method, compressed, expected_size, expected_sha) != crc:
            raise Invalid("ZIP entry CRC differs from the local header")
        entries[name] = (offset, flags, method, crc, compressed, size, directory, raw_name)
        signature = reader.read(4)

    if found != manifest.keys() or not entries:
        raise Invalid("ZIP is missing Git tree files")
    for path in paths:
        parent = path.rpartition("/")[0]
        while parent:
            if paths.get(parent) is False:
                raise Invalid("ZIP file is used as a directory")
            parent = parent.rpartition("/")[0]
    central_start = reader.offset - 4
    seen = set()
    while signature == CENTRAL:
        made, _, flags, method, _, _, crc, compressed, size, name_len, extra_len, comment_len, disk, _, external, offset = reader.unpack("<6H3L5H2L")
        raw_name = reader.read(name_len)
        extra = reader.read(extra_len)
        reader.read(comment_len)
        size, compressed, offset, disk = zip64_values(extra, size, compressed, offset, disk)
        name = decode_name(raw_name, flags)
        if disk or name in seen or name not in entries:
            raise Invalid("duplicate, unknown or multi-disk ZIP entry")
        local = entries[name]
        if local[:6] != (offset, flags, method, crc, compressed, size) or local[7] != raw_name:
            raise Invalid("ZIP central directory differs from the local header")
        unix_type = (external >> 16) & 0o170000 if made >> 8 == 3 else 0
        if unix_type not in (0, 0o040000 if local[6] else 0o100000):
            raise Invalid("unsupported ZIP entry type")
        seen.add(name)
        signature = reader.read(4)
    central_end = reader.offset - 4
    if seen != entries.keys():
        raise Invalid("ZIP central directory is incomplete")

    extended = None
    if signature == END64:
        length, = reader.unpack("<Q")
        if not 44 <= length <= 4096:
            raise Invalid("invalid ZIP64 end record length")
        _, _, disk, central_disk, disk_count, count, size, offset = reader.unpack("<2H2L4Q")
        reader.read(length - 44)
        if disk or central_disk or disk_count != count:
            raise Invalid("invalid ZIP64 disk or entry count")
        extended = (count, size, offset)
        signature = reader.read(4)
        if signature != LOCATOR64:
            raise Invalid("missing ZIP64 locator")
        disk, record_offset, disks = reader.unpack("<LQL")
        if disk or disks != 1 or record_offset != central_end:
            raise Invalid("invalid ZIP64 locator")
        signature = reader.read(4)
    if signature != END:
        raise Invalid("ZIP end record is missing")
    disk, central_disk, disk_count, count, size, offset, comment_len = reader.unpack("<4H2LH")
    reader.read(comment_len)
    trailing = end_of_stream() if end_of_stream else source.read(1)
    if trailing:
        raise Invalid("trailing ZIP data")
    if disk or central_disk or (disk_count != count and disk_count != 0xffff and count != 0xffff):
        raise Invalid("invalid ZIP disk or entry count")
    actual = (len(entries), central_end - central_start, central_start)
    if extended:
        values = (disk_count, count, size, offset)
        sentinels = (0xffff, 0xffff, 0xffffffff, 0xffffffff)
        expected = (actual[0], *actual)
        if extended != actual or any(value != sentinel and value != target for value, sentinel, target in
                                     zip(values, sentinels, expected)):
            raise Invalid("ZIP64 end record differs from the central directory")
    elif (disk_count, count, size, offset) != (actual[0], *actual):
        raise Invalid("ZIP end record differs from the central directory")
    return {"files": len(manifest), "archive_bytes": reader.offset, "entries": len(entries)}


def github(path):
    for attempt in range(3):
        try:
            result = subprocess.run(["gh", "api", "--method", "GET", path], capture_output=True,
                                    text=True, check=True, timeout=60)
            break
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)
    return json.loads(result.stdout)


def get_manifest(repo, tag):
    base = f"repos/{repo}/git"
    ref = github(f"{base}/ref/tags/{tag}")["object"]
    for _ in range(8):
        if ref["type"] != "tag":
            break
        ref = github(f"{base}/tags/{ref['sha']}")["object"]
    if ref["type"] != "commit":
        raise Invalid("tag does not resolve to a commit")
    commit = ref["sha"]
    tree = github(f"{base}/commits/{commit}")["tree"]["sha"]
    response = github(f"{base}/trees/{tree}?recursive=1")
    if response.get("truncated"):
        raise Invalid("Git tree is truncated")
    manifest = {}
    for entry in response["tree"]:
        if entry["type"] == "tree":
            continue
        if entry["type"] != "blob" or entry["mode"] not in ("100644", "100755"):
            raise Invalid("Git tree contains an unsupported entry")
        name = entry["path"]
        safe_name(name)
        manifest[name] = (entry["size"], entry["sha"])
    if not manifest:
        raise Invalid("Git tree is empty")
    return commit, manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", help="GitHub owner/repository")
    parser.add_argument("tag", help="snapshot tag")
    parser.add_argument("--rate-mib", type=int, default=8, help="maximum download rate in MiB/s (default 8)")
    parser.add_argument("--reconnect", action="store_true", help="replay and authenticate the stream after a network interruption")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", args.repo):
        parser.error("expected owner/repository")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", args.tag) or args.rate_mib < 1:
        parser.error("invalid tag or rate")
    commit, manifest = get_manifest(args.repo, args.tag)
    url = f"https://codeload.github.com/{args.repo}/zip/refs/tags/{args.tag}"
    if args.reconnect:
        from http_stream import ReconnectingStream
        with ReconnectingStream(url, args.rate_mib * 1024**2) as source:
            result = verify(source, manifest, source.finish)
        current_commit, _ = get_manifest(args.repo, args.tag)
        if current_commit != commit:
            raise Invalid("tag changed during verification")
        print(json.dumps({"repo": args.repo, "tag": args.tag, "commit": commit, **result}, sort_keys=True))
        return
    process = subprocess.Popen(
        ["curl", "--fail", "--location", "--silent", "--show-error", "--limit-rate",
         f"{args.rate_mib}M", url], stdout=subprocess.PIPE,
    )
    try:
        result = verify(process.stdout, manifest)
        if process.wait() != 0:
            raise Invalid("archive download failed")
        current_commit, _ = get_manifest(repo=args.repo, tag=args.tag)
        if current_commit != commit:
            raise Invalid("tag changed during verification")
    finally:
        process.stdout.close()
        if process.poll() is None:
            process.terminate()
            process.wait()
    print(json.dumps({"repo": args.repo, "tag": args.tag, "commit": commit, **result}, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError, struct.error, zlib.error) as exc:
        print(f"Verification failed: {exc}", file=sys.stderr)
        sys.exit(1)
