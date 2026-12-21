"""Start a private conceptual draft. No provider, renderer or Git write is invoked."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    cases = {c['id']: c for c in json.loads((ROOT/'benchmarks/cases.json').read_text())}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('slug', help='new folder name under drafts/')
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--case', choices=cases)
    source.add_argument('--brief', help='a new topic and the intended message')
    parser.add_argument('--audience', choices=('engineering', 'executive', 'poster'),
                        default='engineering')
    args = parser.parse_args()
    if not re.fullmatch('[a-z0-9][a-z0-9-]{0,63}', args.slug):
        parser.error('use a short lowercase ASCII slug with digits or hyphens')
    case = cases.get(args.case, {})
    brief = (args.brief or case.get('brief', '')).strip()
    if not brief:
        parser.error('empty brief')
    if args.case and args.audience != 'engineering':
        parser.error('benchmark briefs use engineering mode. Use --brief for another audience')
    checks = '\n'.join('- [ ] '+rule for rule in case.get('mustShow', ['列出不可省略的科學關係']))
    files = {
        'brief.md': f"""# {args.slug}

{args.audience} · conceptual

{brief}

## 讀者看完要能回答

{case.get('question', '待補')}

## 驗收條件

{checks}

## 局部修改試驗

{case.get('edit', '指定一個目標、預期變更及必須保持不變的物件。')}
""",
        'knowledge.md': f"""# 待查證

候選來源　{case.get('source', '待補')}

| 主張 | 來源與定位 | 前提與單位 | 不確定性與審查 |
|---|---|---|---|
| 待補 | 待補 | 待補 | 未審 |
""",
        'plan.md': f"""# 視覺計畫

既有參考場景　{case.get('baseline') or '無'}

- 閱讀順序與主視覺
- 核心物件 ID、關係、座標與圖層
- 選擇繪圖工具的理由及可編輯範圍
- 需要人工確認的地方
- 重建與驗證指令
""",
        'validation.json': json.dumps({
            'id': args.slug, 'case': args.case, 'stage': 'draft',
            'checks': {name: 'Not Tested' for name in
                       ('sources', 'science', 'geometry', 'visual', 'edit', 'export', 'human')},
            'evidence': [], 'limitations': ['No scene or figure generated yet.']
        }, indent=2) + '\n'
    }
    drafts = ROOT/'drafts'
    if drafts.is_symlink():
        parser.error('drafts must be a local directory')
    out = drafts/args.slug
    try:
        out.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        parser.error(f'{out} already exists. Choose a new slug')
    for name, body in files.items():
        (out/name).write_text(body, encoding='utf-8')
    print(f'{out}/brief.md — draft only. Verify sources before drawing.')


if __name__ == '__main__':
    main()
