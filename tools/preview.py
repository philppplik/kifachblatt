"""Preview extensionless public URLs on loopback. No external scripts or form submissions."""
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, unquote


class Preview(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Robots-Tag', 'noindex')
        self.send_header('Content-Security-Policy', "script-src 'self' 'unsafe-inline'; connect-src 'self'; form-action 'none'; frame-src 'self'")
        super().end_headers()

    def send_head(self):
        path = unquote(urlsplit(self.path).path)
        if path == '/artikelwerkstatt':
            from werkstatt import sample
            from io import BytesIO
            from html import escape
            try:
                doc = sample().encode('utf8')
                self.send_response(200)
            except (ValueError, KeyError, TypeError, AttributeError) as error:
                doc = ('<!doctype html><html lang="de"><meta charset="utf-8">'
                       '<meta name="viewport" content="width=device-width,initial-scale=1">'
                       '<title>Artikelwerkstatt</title><link rel="stylesheet" href="/style.css">'
                       '<main class="wrap"><h1>Beispielartikel prüfen</h1>'
                       f'<p>docs/beispiel.json · {escape(str(error))}</p>'
                       '<p>Datei korrigieren, speichern und die Seite neu laden.</p></main></html>').encode()
                self.send_response(422)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Content-Length',str(len(doc)))
            self.end_headers()
            return BytesIO(doc)
        parts = path.strip('/').split('/')
        if any(s.startswith('.') for s in parts) or '\\' in path or parts[0] in ('tools','content','tests','docs'):
            return self.send_error(404)
        file = Path(self.translate_path(path))
        if not path.endswith('/') and not file.suffix and file.with_suffix('.html').is_file():
            self.path = path + '.html'
        return super().send_head()

    def list_directory(self, path):
        return self.send_error(404)


if __name__ == '__main__':
    os.chdir(Path(__file__).resolve().parents[1])
    ThreadingHTTPServer(('127.0.0.1', 8241), Preview).serve_forever()
