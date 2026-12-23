#!/usr/bin/env python3
"""Check Java and Geyser status from an external network."""

import argparse
import json
import secrets
import socket
import statistics
import struct
import time

from check_geyser import raknet, signaling


def varint(value):
    result = bytearray()
    while value > 127:
        result.append((value & 127) | 128)
        value >>= 7
    result.append(value)
    return bytes(result)


def exact(stream, size):
    data = bytearray()
    while len(data) < size:
        chunk = stream.recv(size - len(data))
        if not chunk:
            raise ValueError("incomplete response")
        data.extend(chunk)
    return bytes(data)


def read_varint(stream):
    value = 0
    for shift in range(0, 35, 7):
        byte = exact(stream, 1)[0]
        value |= (byte & 127) << shift
        if not byte & 128:
            return value
    raise ValueError("invalid length")


def frame(payload):
    return varint(len(payload)) + payload


def java_status(host, port, timeout):
    name = host.encode("utf-8")
    handshake = b"\x00" + varint(0) + varint(len(name)) + name + struct.pack(">H", port) + b"\x01"
    try:
        with socket.create_connection((host, port), timeout=timeout) as stream:
            stream.settimeout(timeout)
            stream.sendall(frame(handshake) + frame(b"\x00"))
            length = read_varint(stream)
            if not 2 <= length <= 1 << 20 or exact(stream, 1) != b"\x00":
                return False, "invalid status packet"
            payload = exact(stream, length - 1)
            size = 0
            for i, byte in enumerate(payload[:5]):
                size |= (byte & 127) << (7 * i)
                if not byte & 128:
                    body = payload[i + 1:]
                    if len(body) != size or not isinstance(json.loads(body), dict):
                        return False, "invalid status JSON"
                    break
            else:
                return False, "invalid status length"
            marker = secrets.token_bytes(8)
            stream.sendall(frame(b"\x01" + marker))
            if read_varint(stream) != 9 or exact(stream, 9) != b"\x01" + marker:
                return False, "invalid pong"
    except (OSError, ValueError, UnicodeError) as error:
        return False, type(error).__name__
    return True, "Java status and ping responded"


def check(host, java_port, bedrock_port, timeout, attempts):
    checks = (
        ("java", java_status, java_port),
        ("bedrock_signaling", signaling, bedrock_port),
        ("bedrock_raknet", raknet, bedrock_port),
    )
    results = {}
    for name, probe, port in checks:
        samples, failures = [], []
        for _ in range(attempts):
            start = time.monotonic()
            ok, detail = probe(host, port, timeout)
            elapsed = (time.monotonic() - start) * 1000
            if ok:
                samples.append(elapsed)
            else:
                failures.append(detail)
        results[name] = {
            "passed": len(samples),
            "attempts": attempts,
            "median_check_ms": round(statistics.median(samples), 1) if samples else None,
            "failures": failures,
        }
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host")
    parser.add_argument("--java-port", type=int, default=25565)
    parser.add_argument("--bedrock-port", type=int, default=19132)
    parser.add_argument("--timeout", type=float, default=5)
    parser.add_argument("--attempts", type=int, default=3)
    args = parser.parse_args()
    if not (1 <= args.java_port <= 65535 and 1 <= args.bedrock_port <= 65535
            and 0 < args.timeout <= 30 and 1 <= args.attempts <= 5):
        parser.error("invalid port, timeout or attempt count")
    results = check(args.host, args.java_port, args.bedrock_port, args.timeout, args.attempts)
    print(json.dumps(results, indent=2))
    print("Status checks do not verify authenticated gameplay or WebRTC.")
    return 0 if all(result["passed"] == args.attempts for result in results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
