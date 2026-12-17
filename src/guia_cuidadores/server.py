
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import demo, explain
from .web import PAGINA

PORTA = 11660

class Handler(BaseHTTPRequestHandler):
    def _send(self, tipo, corpo, status=200):
        dados = corpo.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        self.wfile.write(dados)
    def do_GET(self):
        if self.path == "/api/health":
            self._send("application/json", json.dumps({"ok": True, "agente": "ara1166", "porta": PORTA}))
        elif self.path == "/api/demo":
            self._send("application/json", json.dumps(demo(), ensure_ascii=False))
        else:
            self._send("text/html; charset=utf-8", PAGINA)
    def do_POST(self):
        if self.path != "/api/guide":
            self._send("application/json", json.dumps({"error": "not found"}), 404)
            return
        try:
            corpo = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            resultado = explain(corpo.get("term", ""), corpo.get("familiarity", 2))
            self._send("application/json", json.dumps(resultado, ensure_ascii=False))
        except Exception as exc:
            self._send("application/json", json.dumps({"error": str(exc)}), 400)
    def log_message(self, *args):
        pass

def serve():
    print(f"ARA 1166 at http://127.0.0.1:{PORTA}/")
    HTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
