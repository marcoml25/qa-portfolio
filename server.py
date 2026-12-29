import json
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        found = self.path == '/orders/101'
        data = {'id': 101, 'due_cents': 1500, 'currency': 'USD'} if found else {'error': 'order_not_found'}
        body = json.dumps(data).encode()
        self.send_response(200 if found else 404)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == '__main__':
    HTTPServer(('127.0.0.1', 8765), Handler).serve_forever()
