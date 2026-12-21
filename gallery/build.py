"""Build a local, single-file gallery from the repository's public examples."""
from base64 import b64encode
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
GALLERY = ROOT/'gallery'
TYPES = {'svg': 'image/svg+xml', 'png': 'image/png',
         'pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation'}
VIEWS = {
    'etching': [('分層圖解', 'plasma-v2/figure'), ('透明素材', 'plasma-v2/art'), ('投影片', 'plasma/figure')],
    'kv-cache': [('工程版', 'kv/figure'), ('主管版', 'executive/figure')]
}


def assets(stem):
    for ext, mime in TYPES.items():
        if ext == 'pptx' and stem.startswith('plasma-v2/'):
            continue
        path = ROOT / f'{stem}.{ext}'
        if path.resolve() != path:
            raise ValueError(f'Unexpected asset link: {path}')
        yield ext, mime, path


def payload(online=False):
    cases = json.loads((ROOT/'benchmarks/cases.json').read_text())
    for case in cases:
        case['views'] = []
        for label, stem in VIEWS.get(case['id'], []):
            files = {}
            for ext, mime, asset in assets(stem):
                files[ext] = (f'/assets/{stem}.{ext}' if online else
                              f'data:{mime};base64,' + b64encode(asset.read_bytes()).decode('ascii'))
            case['views'].append(dict(label=label, stem=stem, files=files))
    return json.dumps(cases, ensure_ascii=False).replace('<', r'\u003c')


def render(online=False):
    template = (GALLERY/'index.html').read_text(encoding='utf-8')
    if online:
        template = template.replace('科學插圖庫 · 離線版',
                                    '<a href="/SciVis-Studio.zip" download>下載圖庫 ZIP</a>')
    return template.replace('[] /*CATALOG*/', payload(online))


if __name__ == '__main__':
    out = ROOT/'drafts/scivis-gallery.html'
    if out.parent.is_symlink() or out.is_symlink():
        raise SystemExit('Refusing to write through a symlink')
    out.parent.mkdir(exist_ok=True)
    out.write_text(render(), encoding='utf-8')
    print(out)
