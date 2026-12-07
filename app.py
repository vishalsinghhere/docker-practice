from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Hello from Docker! Server is up and running.")


if __name__ == "__main__":
    print("Server running on port 8000...")
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()