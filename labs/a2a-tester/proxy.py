"""Tiny CORS pass-through proxy for the A2A Tester (stdlib only).

Usage: python proxy.py [port]   (default 8787)
The tester calls http://localhost:8787/proxy?url=<target>. Responses (including SSE) are streamed back with CORS headers.
Only for local testing: it forwards to any URL you give it.
"""
import sys, urllib.request, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOP = {"host", "origin", "referer", "content-length", "connection", "accept-encoding"}

class H(BaseHTTPRequestHandler):
    def cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Expose-Headers", "*")

    def do_OPTIONS(self):
        self.send_response(204); self.cors(); self.end_headers()

    def fwd(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        url = (q.get("url") or [""])[0]
        if not url.startswith(("http://", "https://")):
            self.send_response(400); self.cors(); self.end_headers(); self.wfile.write(b"missing ?url="); return
        n = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(n) if n else None
        hdrs = {k: v for k, v in self.headers.items() if k.lower() not in HOP}
        req = urllib.request.Request(url, data=body, headers=hdrs, method=self.command)
        try:
            r = urllib.request.urlopen(req, timeout=300)
        except urllib.error.HTTPError as e:
            r = e
        self.send_response(r.status if hasattr(r, "status") else r.code)
        for k, v in r.headers.items():
            if k.lower() not in ("transfer-encoding", "connection", "content-length") and not k.lower().startswith("access-control"):
                self.send_header(k, v)
        self.cors(); self.end_headers()
        while True:
            chunk = r.read1(4096) if hasattr(r, "read1") else r.read(4096)
            if not chunk: break
            self.wfile.write(chunk); self.wfile.flush()

    do_GET = do_POST = fwd

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8787
    print(f"A2A tester proxy on http://localhost:{port}/proxy?url=...")
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
