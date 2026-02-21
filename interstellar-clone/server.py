import base64
import mimetypes
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlparse, unquote
from urllib.request import Request, urlopen

PORT = int(os.environ.get("PORT", "4173"))
ROOT = Path(__file__).resolve().parent


def to_proxy_path(raw_url: str) -> str:
    encoded = base64.b64encode(raw_url.encode("utf-8")).decode("ascii")
    return f"/service/{encoded}"


def rewrite_html(html: str, base_url: str) -> str:
    pattern = re.compile(r"\b(href|src|action)=([\"'])(.*?)\2", re.IGNORECASE)

    def replace(match: re.Match[str]) -> str:
        attr, quote, value = match.group(1), match.group(2), match.group(3).strip()
        if not value or value.startswith("#") or value.startswith("data:") or value.startswith("javascript:"):
            return match.group(0)

        absolute = urljoin(base_url, value)
        return f"{attr}={quote}{to_proxy_path(absolute)}{quote}"

    return pattern.sub(replace, html)


class ProxyHandler(BaseHTTPRequestHandler):
    server_version = "InterstellarProxy/1.0"

    def _send(self, status: int, body: bytes, content_type: str = "text/plain; charset=utf-8", extra_headers: dict | None = None, *, send_body: bool = True) -> None:
        self.send_response(status)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Type", content_type)
        if extra_headers:
            for key, value in extra_headers.items():
                self.send_header(key, value)
        self.end_headers()
        if send_body:
            self.wfile.write(body)

    def do_HEAD(self) -> None:
        path = self.path.split("?", 1)[0]

        if path.startswith("/service/"):
            self.handle_proxy(path, send_body=False)
            return

        self.handle_static(path, send_body=False)

    def do_GET(self) -> None:
        path = self.path.split("?", 1)[0]

        if path.startswith("/service/"):
            self.handle_proxy(path)
            return

        self.handle_static(path)

    def handle_proxy(self, path: str, send_body: bool = True) -> None:
        encoded = unquote(path[len("/service/"):])

        try:
            target = base64.b64decode(encoded).decode("utf-8")
            parsed = urlparse(target)
            if parsed.scheme not in {"http", "https"} or not parsed.netloc:
                raise ValueError("Invalid URL")
        except Exception:
            self._send(400, b"Invalid proxy URL", send_body=send_body)
            return

        request = Request(target, headers={"User-Agent": "InterstellarProxy/1.0"})

        try:
            with urlopen(request, timeout=20) as upstream:
                content_type = upstream.headers.get_content_type()
                full_content_type = upstream.headers.get("Content-Type", "application/octet-stream")
                status = upstream.getcode()
                upstream_url = upstream.geturl()
                body = upstream.read()

            headers = {"X-Proxy-Target": upstream_url}

            if content_type == "text/html":
                rewritten = rewrite_html(body.decode("utf-8", errors="replace"), upstream_url)
                self._send(status, rewritten.encode("utf-8"), "text/html; charset=utf-8", headers, send_body=send_body)
                return

            self._send(status, body, full_content_type, headers, send_body=send_body)
        except HTTPError as error:
            self._send(error.code, f"Proxy fetch failed: {error.reason}".encode("utf-8"), send_body=send_body)
        except URLError as error:
            self._send(502, f"Proxy fetch failed: {error.reason}".encode("utf-8"), send_body=send_body)
        except Exception as error:
            self._send(502, f"Proxy fetch failed: {error}".encode("utf-8"), send_body=send_body)

    def handle_static(self, path: str, send_body: bool = True) -> None:
        route = "/index.html" if path == "/" else path
        candidate = (ROOT / route.lstrip("/")).resolve()

        if ROOT not in candidate.parents and candidate != ROOT:
            self._send(403, b"Forbidden", send_body=send_body)
            return

        if not candidate.exists() or not candidate.is_file():
            self._send(404, b"Not found", send_body=send_body)
            return

        content_type = mimetypes.guess_type(str(candidate))[0] or "application/octet-stream"
        self._send(200, candidate.read_bytes(), content_type, send_body=send_body)


def run() -> None:
    with ThreadingHTTPServer(("0.0.0.0", PORT), ProxyHandler) as server:
        print(f"Interstellar proxy server running at http://localhost:{PORT}")
        server.serve_forever()


if __name__ == "__main__":
    run()
