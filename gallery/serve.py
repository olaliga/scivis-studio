"""Serve the public example set only. Default to loopback for local use."""
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from urllib.parse import urlsplit
from zipfile import ZipFile, ZIP_DEFLATED

from build import VIEWS, assets, render


def routes():
    table = {'/': ('text/html; charset=utf-8', render(online=True).encode(), None)}
    for views in VIEWS.values():
        for _, stem in views:
            for ext, mime, path in assets(stem):
                data = path.read_bytes()
                name = stem.replace('/', '-') + '.' + ext
                table[f'/download/{stem}.{ext}'] = mime, data, name
                if ext == 'png':
                    table[f'/assets/{stem}.png'] = mime, data, None

    bundle = BytesIO()
    with ZipFile(bundle, 'w', compression=ZIP_DEFLATED) as archive:
        archive.writestr('SciVis-Studio.html', render())
        archive.writestr('README.txt', '解壓縮後用桌面瀏覽器開啟 SciVis-Studio.html。手機可直接開啟 PNG 圖片。')
        for url, (_, data, _) in table.items():
            if url.startswith('/assets/'):
                archive.writestr(url.removeprefix('/assets/'), data)
    table['/SciVis-Studio.zip'] = 'application/zip', bundle.getvalue(), 'SciVis-Studio.zip'
    return table


class Gallery(BaseHTTPRequestHandler):
    def do_HEAD(self):
        item = self.server.files.get(urlsplit(self.path).path)
        if item is None:
            self.send_error(404)
            return
        mime, data, name = item
        self.send_response(200)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Cache-Control', 'no-store')
        if name:
            self.send_header('Content-Disposition', f'attachment; filename="{name}"')
        self.end_headers()
        return data

    def do_GET(self):
        data = self.do_HEAD()
        if data is not None:
            self.wfile.write(data)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--bind', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=3000)
    args = parser.parse_args()
    with ThreadingHTTPServer((args.bind, args.port), Gallery) as server:
        server.files = routes()
        server.serve_forever()
