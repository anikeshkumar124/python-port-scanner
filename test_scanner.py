import socket
import unittest

from scanner import parse_ports, scan


class ScannerTests(unittest.TestCase):
    def test_parse_ports(self):
        self.assertEqual(parse_ports("80,22,8000-8002"), [22, 80, 8000, 8001, 8002])
        with self.assertRaises(ValueError):
            parse_ports("0")

    def test_finds_local_listener(self):
        with socket.socket() as server:
            server.bind(("127.0.0.1", 0))
            server.listen()
            port = server.getsockname()[1]
            self.assertEqual(scan("127.0.0.1", [port]), [port])


if __name__ == "__main__":
    unittest.main()
