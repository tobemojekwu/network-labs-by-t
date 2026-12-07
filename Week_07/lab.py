"""Identify the temporary HTTP service started by this script on loopback."""

import argparse
import socket
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

LOOPBACK = "127.0.0.1"
BODY = b"Week 07 isolated HTTP training service\n"


class Handler(BaseHTTPRequestHandler):
    def handle(self):
        try:
            super().handle()
        except (ConnectionResetError, BrokenPipeError):
            print("Training HTTP connection closed by client.", flush=True)

    def do_HEAD(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(BODY)))
        self.end_headers()

    def do_GET(self):
        self.do_HEAD()
        self.wfile.write(BODY)

    def log_message(self, format, *args):
        print("Training HTTP request:", format % args, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--nmap", action="store_true", help="identify only the temporary HTTP service"
    )
    args = parser.parse_args()

    scanner = None
    if args.nmap:
        try:
            import nmap
        except ImportError:
            parser.exit(1, "Install the python-nmap package in this environment.\n")
        try:
            scanner = nmap.PortScanner()
        except nmap.PortScannerError as error:
            parser.exit(1, f"Python-Nmap setup error: {error}\n")

    with HTTPServer((LOOPBACK, 0), Handler) as server:
        port = server.server_port
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            print("Local DNS:", socket.gethostbyname("localhost"), flush=True)
            print(f"Training service: {LOOPBACK}:{port}", flush=True)
            request = urllib.request.Request(
                f"http://{LOOPBACK}:{port}/", method="HEAD"
            )
            opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
            with opener.open(request, timeout=5) as response:
                print(
                    "Observed HTTP:",
                    response.status,
                    response.headers["Server"],
                    response.headers["Content-Type"],
                    flush=True,
                )
            print(
                "Known service: Python HTTPServer with HEAD and GET handlers",
                flush=True,
            )

            if scanner is not None:
                print(
                    "Nmap version:",
                    ".".join(map(str, scanner.nmap_version())),
                    flush=True,
                )
                scanner.scan(
                    LOOPBACK,
                    str(port),
                    arguments="-sT -Pn -n -sV --version-light",
                    timeout=45,
                )
                service = scanner[LOOPBACK].get("tcp", {}).get(port)
                if not service or service.get("state") != "open":
                    parser.exit(1, "Nmap did not report the temporary port as open.\n")
                print(scanner.csv(), end="", flush=True)
            else:
                with socket.create_connection((LOOPBACK, port), timeout=2):
                    print("TCP connection to training service: succeeded", flush=True)
        finally:
            server.shutdown()
            thread.join()
    print("Training service stopped.", flush=True)


if __name__ == "__main__":
    main()
