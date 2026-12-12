"""넘겨요 악보 인식(OMR) 서버: 사진/PDF를 받아 homr로 MusicXML로 바꿔 돌려줘요.

- 표준 라이브러리만 써요 (homr는 명령어로 실행). 
- POST /omr  : 본문에 파일(사진 또는 PDF)을 그대로 보내요. 응답: {"ok":true,"musicxml":"...","pages":N}
- GET  /     : 살아 있는지 확인 (응답: ok)
환경 변수: PORT(기본 8080), API_KEY(있으면 X-API-Key 헤더가 같아야 해요),
           ALLOWED_ORIGINS(쉼표로 구분, 기본 https://yooneees2.github.io), MAX_PAGES(기본 4), HOMR_TIMEOUT(초, 기본 280)
"""
import glob, json, os, subprocess, sys, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = int(os.environ.get("PORT", "8080"))
API_KEY = os.environ.get("API_KEY", "")
ORIGINS = [o.strip() for o in os.environ.get("ALLOWED_ORIGINS", "https://yooneees2.github.io").split(",") if o.strip()]
MAX_PAGES = int(os.environ.get("MAX_PAGES", "4"))
TIMEOUT = int(os.environ.get("HOMR_TIMEOUT", "280"))
MAX_BYTES = 12 * 1024 * 1024
HOMR = os.environ.get("HOMR_BIN", "homr")
BUSY = threading.Lock()  # 한 번에 한 장씩만 (메모리·비용을 지키려고)


def sniff(b):
    if b[:5] == b"%PDF-":
        return "pdf"
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return "png"
    if b[:3] == b"\xff\xd8\xff":
        return "jpg"
    return None


def recognize(data):
    kind = sniff(data)
    if not kind:
        raise ValueError("PDF, PNG, JPG 파일만 읽을 수 있어요")
    with tempfile.TemporaryDirectory() as d:
        if kind == "pdf":
            src = os.path.join(d, "in.pdf")
            open(src, "wb").write(data)
            subprocess.run(["pdftoppm", "-r", "200", "-png", "-l", str(MAX_PAGES), src, os.path.join(d, "page")], check=True, timeout=120)
            files = sorted(glob.glob(os.path.join(d, "page*.png")))
        else:
            p = os.path.join(d, "score." + kind)
            open(p, "wb").write(data)
            files = [p]
        if not files:
            raise ValueError("쪽을 읽지 못했어요")
        r = subprocess.run([HOMR] + files, cwd=d, capture_output=True, text=True, timeout=TIMEOUT)
        outs = sorted(glob.glob(os.path.join(d, "**", "*.musicxml"), recursive=True) + glob.glob(os.path.join(d, "**", "*.xml"), recursive=True))
        merged = [o for o in outs if os.path.basename(o).startswith("merged")]
        pick = (merged or outs or [None])[0]
        if not pick:
            tail = (r.stderr or r.stdout or "")[-400:]
            raise RuntimeError("악보를 인식하지 못했어요 (homr 종료 코드 %s) %s" % (r.returncode, tail))
        return open(pick, encoding="utf-8").read(), len(files)


class H(BaseHTTPRequestHandler):
    def _cors(self):
        o = self.headers.get("Origin", "")
        if o in ORIGINS or "*" in ORIGINS:
            self.send_header("Access-Control-Allow-Origin", o or "*")
            self.send_header("Vary", "Origin")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-API-Key")
        self.send_header("Access-Control-Allow-Methods", "POST, GET, OPTIONS")

    def _send(self, code, obj, ctype="application/json; charset=utf-8"):
        body = obj.encode() if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code); self._cors()
        self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.send_header("Content-Length", "0"); self.end_headers()

    def do_GET(self):
        self._send(200, "ok", "text/plain; charset=utf-8")

    def do_POST(self):
        if self.path.split("?")[0] != "/omr":
            return self._send(404, {"ok": False, "error": "없는 주소예요"})
        if API_KEY and self.headers.get("X-API-Key", "") != API_KEY:
            return self._send(401, {"ok": False, "error": "허용되지 않은 요청이에요"})
        try:
            n = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            n = 0
        if n <= 0 or n > MAX_BYTES:
            return self._send(413, {"ok": False, "error": "파일은 12MB 이하여야 해요"})
        data = self.rfile.read(n)
        if not BUSY.acquire(blocking=False):
            return self._send(429, {"ok": False, "error": "다른 악보를 읽는 중이에요. 잠시 뒤에 다시 해 주세요"})
        try:
            xml, pages = recognize(data)
            self._send(200, {"ok": True, "musicxml": xml, "pages": pages})
        except ValueError as e:
            self._send(400, {"ok": False, "error": str(e)})
        except subprocess.TimeoutExpired:
            self._send(504, {"ok": False, "error": "시간이 너무 오래 걸려 멈췄어요"})
        except Exception as e:  # noqa
            print("오류:", repr(e), file=sys.stderr, flush=True)
            self._send(500, {"ok": False, "error": str(e)[:500]})
        finally:
            BUSY.release()

    def log_message(self, fmt, *a):
        print("%s %s" % (self.address_string(), fmt % a), flush=True)


if __name__ == "__main__":
    print("OMR 서버 시작: 포트", PORT, "허용 출처", ORIGINS, flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), H).serve_forever()
