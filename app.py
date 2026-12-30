from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
from urllib.parse import unquote, urlsplit

PUBLIC = Path(__file__).parent

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        path = unquote(urlsplit(self.path).path)
        if path == '/health':
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'ok')
            return
        parts = path.strip('/').split('/')
        if not (path == '/' or (len(parts) == 1 and parts[0].endswith('.html'))
                or (len(parts) == 2 and parts[0] == 'captures' and parts[1].endswith('.png'))):
            self.send_error(404)
            return
        super().do_GET()

    def do_HEAD(self):
        self.send_error(405)

if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', int(os.environ.get('PORT', 8106))),
                             partial(Handler, directory=PUBLIC)) as server:
        server.serve_forever()
