from http.server import HTTPServer, BaseHTTPRequestHandler

HOST = "127.0.0.1"
PORT = 20003  # Allocated free TCP port

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        message = """<!DOCTYPE html>
<html>
<body>
    <h1>Welcome to Computer Networks Lab</h1>
    <p>HTTP Communication Successful!</p>
</body>
</html>"""
        self.wfile.write(message.encode("utf-8"))

server = HTTPServer((HOST, PORT), MyHandler)
print(f"HTTP Server running at http://{HOST}:{PORT}")
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nStopping HTTP server...")
finally:
    server.server_close()
