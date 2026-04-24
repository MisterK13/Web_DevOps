#!/usr/bin/env python3
from http.server import HTTPServer, BaseHTTPRequestHandler
import sys

class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            if self.path == '/':
                self.send_response(200)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(b'"Hello from Effective Mobile!"')
            elif self.path == '/favicon.ico':
                self.send_response(404)
                self.end_headers()
            else:
                self.send_response(404)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(b'Not Found')
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.stderr.flush()

    def log_message(self, format, *args):
        print(f"{self.address_string()} - {format % args}")
        sys.stdout.flush()

if __name__ == '__main__':
    print("Starting backend server on port 8000...", flush=True)
    try:
        server = HTTPServer(('0.0.0.0', 8000), HelloHandler)
        print("Backend server is running...", flush=True)
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...", flush=True)
    except Exception as e:
        print(f"Failed to start server: {e}", file=sys.stderr, flush=True)
        sys.exit(1)