"""Concurrent TCP connect port scanner.

Scan only machines you own or have written permission to test.
"""
import argparse
import socket
from concurrent.futures import ThreadPoolExecutor


def parse_ports(spec):
    """Turn '22,80,8000-8010' into a sorted list of port numbers."""
    ports = set()
    for part in spec.split(","):
        lo, _, hi = part.partition("-")
        lo, hi = int(lo), int(hi or lo)
        if not 1 <= lo <= hi <= 65535:
            raise ValueError(f"bad port range: {part}")
        ports.update(range(lo, hi + 1))
    return sorted(ports)


def is_open(host, port, timeout=0.5):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def scan(host, ports, workers=100, timeout=0.5):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = pool.map(lambda p: is_open(host, p, timeout), ports)
        return [p for p, open_ in zip(ports, results) if open_]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("host", nargs="?", default="127.0.0.1")
    ap.add_argument("-p", "--ports", default="1-1024")
    args = ap.parse_args()
    for port in scan(args.host, parse_ports(args.ports)):
        print(f"{port}/tcp open")


if __name__ == "__main__":
    main()
