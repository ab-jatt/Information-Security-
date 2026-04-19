from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b"Server is running")

server = HTTPServer(('localhost', 8080), SimpleHandler)
print("Server running on port 8080...")
server.serve_forever()