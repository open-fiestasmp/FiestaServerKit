#!/usr/bin/env python3
"""Check Geyser's built-in HTTP signaling and RakNet status from this host."""

import argparse
import http.client
import json
import os
import socket
import struct
import time

MAGIC = bytes.fromhex("00ffff00fefefefefdfdfdfd12345678")


def signaling(host, port, timeout):
    connection = http.client.HTTPConnection(host, port, timeout=timeout)
    try:
        connection.request("GET", "/v1/join", headers={"User-Agent": "Minecraft"})
        response = connection.getresponse()
        body = response.read(65537)
        if response.status != 200:
            return False, f"HTTP {response.status}"
        if len(body) > 65536:
            return False, "response too large"
        try:
            data = json.loads(body)
        except (ValueError, UnicodeError):
            return False, "invalid JSON"
        if not isinstance(data, dict) or "protocol" not in data:
            return False, "unexpected response"
        return True, "Geyser signaling responded"
    except (OSError, http.client.HTTPException) as error:
        return False, type(error).__name__
    finally:
        connection.close()


def raknet(host, port, timeout):
    packet = b"\x01" + struct.pack(">Q", int(time.time() * 1000)) + MAGIC + os.urandom(8)
    try:
        addresses = socket.getaddrinfo(host, port, type=socket.SOCK_DGRAM)
    except OSError as error:
        return False, type(error).__name__
    last_error = "no address"
    for family, kind, protocol, _, address in addresses:
        try:
            with socket.socket(family, kind, protocol) as sock:
                sock.settimeout(timeout)
                sock.sendto(packet, address)
                reply, sender = sock.recvfrom(4096)
                if sender[:2] != address[:2]:
                    return False, "reply from a different endpoint; check from an external network"
                if len(reply) >= 9 and reply[1:9] != packet[1:9]:
                    return False, "reply does not match the request"
                if len(reply) >= 35 and reply[0] == 0x1C and reply[17:33] == MAGIC:
                    return True, "RakNet status responded"
                last_error = "unexpected response"
        except OSError as error:
            last_error = type(error).__name__
    return False, last_error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", help="public Bedrock hostname or address")
    parser.add_argument("--port", type=int, default=19132)
    parser.add_argument("--timeout", type=float, default=4)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535 or not 0 < args.timeout <= 30:
        parser.error("port must be 1–65535 and timeout must be 0–30 seconds")

    results = {
        "signaling_tcp": signaling(args.host, args.port, args.timeout),
        "raknet_udp": raknet(args.host, args.port, args.timeout),
    }
    for name, (ok, detail) in results.items():
        print(f"{name}: {'PASS' if ok else 'FAIL'} ({detail})")
    print("WebRTC UDP and authenticated gameplay require a Bedrock client test.")
    return 0 if all(ok for ok, _ in results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
