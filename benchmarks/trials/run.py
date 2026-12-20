"""Freeze one SciVis benchmark and inspect four independently recorded runs."""
import argparse
from hashlib import sha256
from html import escape
import json
from math import isfinite
from pathlib import Path
import re
import subprocess

BENCHMARKS = Path(__file__).resolve().parents[1]
METHODS = {'A': '程式繪製', 'B': '直接生成', 'C': '規劃與審查', 'D': '混合圖層'}
STATES = ('Not Tested', 'Passed', 'Failed', 'Blocked')
REVIEWS = ('reader', 'expert', 'edit')


def revision():
    try:
        return subprocess.check_output(
            ['git', 'rev-parse', 'HEAD'], cwd=BENCHMARKS, stderr=subprocess.DEVNULL,
            text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        return None  # Source archives may not include Git history.


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def init(case_id, folder):
    cases = json.loads((BENCHMARKS / 'cases.json').read_bytes())
    case = next((item for item in cases if item['id'] == case_id), None)
    if case is None:
        raise ValueError(f'Unknown case: {case_id}')
    raw = encode(case)
    rev = revision()
    folder.mkdir(parents=True, exist_ok=False)
    (folder / 'case.json').write_bytes(raw)
    for method in METHODS:
        record = dict(method=method, caseSha256=sha256(raw).hexdigest(), revision=rev,
                      status='Not Tested', notes='', tools={}, artifacts=[],
                      review=dict.fromkeys(REVIEWS, 'Not Tested'),
                      elapsedSeconds=None, costUSD=None)
        (folder / f'{method}.json').write_bytes(encode(record))


def metric(value):
    if value is None:
        return '未知'
    if type(value) not in (int, float) or not isfinite(value) or value < 0:
        raise ValueError('Expected a finite non-negative measurement or null')
    return str(value)


def cell(value):
    return escape(value).replace('|', '&#124;').replace('\n', ' ').replace('\r', ' ')


def report(folder):
    raw = (folder / 'case.json').read_bytes()
    digest = sha256(raw).hexdigest()
    case = json.loads(raw)
    lines = [
        f"# {cell(case['title'])} · 單輪紀錄", '',
        f'輸入 SHA-256 `{digest}`', '',
        '| 方法 | 執行 | 讀者 | 專家 | 編輯 | 秒 | 新增 USD | 素材筆數 | 備註 |',
        '|---|---|---|---|---|---:|---:|---:|---|',
    ]
    revisions = set()
    for method, name in METHODS.items():
        row = json.loads((folder / f'{method}.json').read_bytes())
        if row['method'] != method or row['caseSha256'] != digest:
            raise ValueError(f'{method}: method or input fingerprint mismatch')
        rev = row['revision']
        if rev is not None and not re.fullmatch('[a-f0-9]{40}|[a-f0-9]{64}', rev):
            raise ValueError(f'{method}: invalid Git revision')
        revisions.add(rev)
        if len(revisions) > 1:
            raise ValueError(f'{method}: revision mismatch')
        if not isinstance(row['tools'], dict) or not isinstance(row['notes'], str):
            raise ValueError(f'{method}: expected a tools object and text notes')
        states = [row['status'], *(row['review'][key] for key in REVIEWS)]
        if any(s not in STATES for s in states):
            raise ValueError(f'{method}: invalid status')
        assets = row['artifacts']
        if not isinstance(assets, list) or any(
                not isinstance(asset, dict) or not all(
                    isinstance(asset.get(k), str) and asset[k].strip()
                    for k in ('path', 'source', 'rights')) for asset in assets):
            raise ValueError(f'{method}: each artifact needs path, source and rights')
        if row['status'] == 'Passed' and not (row['tools'] and assets):
            raise ValueError(f'{method}: a completed run requires tools and artifacts')
        columns = [f'{method} {name}', *states, metric(row['elapsedSeconds']),
                   metric(row['costUSD']), str(len(assets)), cell(row['notes'])]
        lines.append('| ' + ' | '.join(columns) + ' |')
    lines.insert(4, f"Git revision `{revisions.pop() or '未知'}`\n")
    lines.extend(['', '執行與人審分開記錄。未知時間及費用不當作零，單輪不計總分或排名。'])
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    create = commands.add_parser('init', help='Create a new trial directory')
    create.add_argument('case')
    create.add_argument('folder', type=Path)
    commands.add_parser('report', help='Print Markdown').add_argument('folder', type=Path)
    args = parser.parse_args()
    try:
        if args.command == 'init':
            init(args.case, args.folder)
            print(args.folder)
        else:
            print(report(args.folder))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
