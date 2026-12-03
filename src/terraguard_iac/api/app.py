from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from .routes import health, scan
from .schemas import validate_scan_payload

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        data = json.dumps(body).encode(); self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/health": self._send(200, health())
        else: self._send(404, {"error": "not found"})
    def do_POST(self):
        if self.path != "/scan": return self._send(404, {"error": "not found"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length > 2_000_000: return self._send(413, {"error": "payload too large"})
            payload = validate_scan_payload(json.loads(self.rfile.read(length) or b"[]"))
            self._send(200, json.loads(scan(payload)))
        except Exception as exc: self._send(400, {"error": str(exc)})

def serve(host="127.0.0.1", port=8765):
    HTTPServer((host, port), Handler).serve_forever()
