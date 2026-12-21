import json
import socket
import struct
import threading
import unittest
from unittest import mock

import check_public_routes as routes


class JavaStatusTests(unittest.TestCase):
    def run_server(self, handler):
        server = socket.socket()
        server.bind(("127.0.0.1", 0))
        server.listen(1)
        server.settimeout(3)
        self.addCleanup(server.close)

        def serve():
            with server.accept()[0] as client:
                client.settimeout(3)
                handler(client)

        thread = threading.Thread(target=serve, daemon=True)
        thread.start()
        self.addCleanup(thread.join, 4)
        return server.getsockname()[1]

    def test_status_and_ping(self):
        def respond(client):
            for _ in range(2):
                routes.exact(client, routes.read_varint(client))
            body = json.dumps({"players": {"online": 2}}).encode()
            client.sendall(routes.frame(b"\x00" + routes.varint(len(body)) + body))
            ping = routes.exact(client, routes.read_varint(client))
            client.sendall(routes.frame(ping))

        self.assertTrue(routes.java_status("127.0.0.1", self.run_server(respond), 2)[0])

    def test_rejects_invalid_json(self):
        def respond(client):
            for _ in range(2):
                routes.exact(client, routes.read_varint(client))
            client.sendall(routes.frame(b"\x00\x03bad"))

        self.assertFalse(routes.java_status("127.0.0.1", self.run_server(respond), 2)[0])

    def test_rejects_wrong_pong(self):
        def respond(client):
            for _ in range(2):
                routes.exact(client, routes.read_varint(client))
            client.sendall(routes.frame(b"\x00\x02{}"))
            routes.exact(client, routes.read_varint(client))
            client.sendall(routes.frame(b"\x01" + bytes(8)))

        self.assertEqual(routes.java_status("127.0.0.1", self.run_server(respond), 2),
                         (False, "invalid pong"))

    def test_reports_each_probe_separately(self):
        with (mock.patch.object(routes, "java_status", return_value=(True, "ok")),
              mock.patch.object(routes, "signaling", return_value=(False, "timeout")),
              mock.patch.object(routes, "raknet", return_value=(True, "ok"))):
            result = routes.check("example.test", 25565, 19132, 2, 2)
        self.assertEqual(result["java"]["passed"], 2)
        self.assertEqual(result["bedrock_signaling"]["failures"], ["timeout", "timeout"])
        self.assertEqual(result["bedrock_raknet"]["passed"], 2)


if __name__ == "__main__":
    unittest.main()
