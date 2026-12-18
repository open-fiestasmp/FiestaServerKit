import http.server
import socket
import threading
import unittest

from check_geyser import MAGIC, raknet, signaling


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200 if self.path == "/v1/join" else 404)
        self.end_headers()
        self.wfile.write(b'{"protocol":2259}')

    def log_message(self, *_):
        pass


class CheckTests(unittest.TestCase):
    def test_signaling(self):
        with http.server.HTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = threading.Thread(target=server.handle_request)
            thread.start()
            self.assertTrue(signaling("127.0.0.1", server.server_port, 2)[0])
            thread.join(2)

    def test_raknet(self):
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
            server.bind(("127.0.0.1", 0))

            def respond():
                packet, address = server.recvfrom(4096)
                self.assertEqual(packet[9:25], MAGIC)
                server.sendto(b"\x1c" + packet[1:9] + bytes(8) + MAGIC + bytes(2), address)

            thread = threading.Thread(target=respond)
            thread.start()
            self.assertTrue(raknet("127.0.0.1", server.getsockname()[1], 2)[0])
            thread.join(2)

    def test_raknet_rejects_reply_from_another_endpoint(self):
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server, socket.socket(
            socket.AF_INET, socket.SOCK_DGRAM
        ) as other:
            server.bind(("127.0.0.1", 0))
            other.bind(("127.0.0.1", 0))

            def respond():
                packet, address = server.recvfrom(4096)
                other.sendto(b"\x1c" + packet[1:9] + bytes(8) + MAGIC + bytes(2), address)

            thread = threading.Thread(target=respond)
            thread.start()
            result = raknet("127.0.0.1", server.getsockname()[1], 2)
            self.assertFalse(result[0])
            self.assertIn("different endpoint", result[1])
            thread.join(2)

    def test_raknet_rejects_unmatched_timestamp(self):
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
            server.bind(("127.0.0.1", 0))

            def respond():
                _, address = server.recvfrom(4096)
                server.sendto(b"\x1c" + bytes(16) + MAGIC + bytes(2), address)

            thread = threading.Thread(target=respond)
            thread.start()
            self.assertEqual(raknet("127.0.0.1", server.getsockname()[1], 2),
                             (False, "reply does not match the request"))
            thread.join(2)

    def test_invalid_signaling(self):
        class Invalid(Handler):
            def do_GET(self):
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"not json")

        with http.server.HTTPServer(("127.0.0.1", 0), Invalid) as server:
            thread = threading.Thread(target=server.handle_request)
            thread.start()
            self.assertEqual(signaling("127.0.0.1", server.server_port, 2), (False, "invalid JSON"))
            thread.join(2)


if __name__ == "__main__":
    unittest.main()
