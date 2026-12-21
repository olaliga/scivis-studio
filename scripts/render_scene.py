"""Render a native plasma-v2 or kv scene into a new directory, never in place."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from scripts.scene_graph import ROOT, adapt, validate

EXPORTS = {'svg': ['figure.svg'], 'png': ['figure.png'], 'html': ['preview.html'],
           'pptx': ['figure.pptx']}


def inspect_scene(scene):
    """Check everything interpolated in SVG/HTML, including non-graph palette entries."""
    if not isinstance(scene, dict) or scene.get('sceneId') not in ('kv', 'plasma-v2'):
        raise ValueError('expected native sceneId kv or plasma-v2')
    name = scene['sceneId']
    template = json.loads((ROOT / name / 'scene.json').read_bytes())
    kv = name == 'kv'
    palette = scene['palette']
    if not isinstance(palette, dict) or palette.keys() != template['palette'].keys():
        raise ValueError('palette keys must match ' + name)
    for key, value in palette.items():
        colors = [value] if kv else value
        pattern = r'[0-9a-fA-F]{6}' if kv else r'#[0-9a-fA-F]{6}'
        if (not isinstance(colors, list) or len(colors) != (1 if kv else 3)
                or any(not isinstance(v, str) or not re.fullmatch(pattern, v) for v in colors)):
            raise ValueError(f'invalid palette.{key}')
    if kv:
        notes = scene['notes']
        if not isinstance(notes, list) or len(notes) != 4:
            raise ValueError('expected four kv notes')
        for i, note in enumerate(notes):
            if not isinstance(note, list) or len(note) != 4 or note[0] not in palette:
                raise ValueError(f'invalid notes[{i}]')
        fields = [scene['title'], scene['tag'], *(v for note in notes for v in note[1:])]
        if not all(isinstance(v, str) and v.strip() for v in fields):
            raise ValueError('expected nonempty title, tag and note text')
    elif len(scene['ions']) != 6:
        raise ValueError('the plasma-v2 annotation template requires six ion trajectories')
    graph = adapt(scene)
    validate(graph)
    original = {node['id']: node for node in adapt(template)['objects']}
    return dict(sceneId=name, comparedWith=name + '/scene.json',
                changedFields=sorted(k for k in template.keys() | scene.keys()
                                     if k not in scene or k not in template or scene[k] != template[k]),
                changedMappedIds=[n['id'] for n in graph['objects'] if n != original.get(n['id'])])


def exports(name, formats):
    choices = dict(EXPORTS)
    if name == 'plasma-v2':
        del choices['pptx']
        for fmt in ('svg', 'png'):
            choices[fmt] = [f'figure.{fmt}', f'art.{fmt}']
    selected = list(choices) if formats is None else formats.split(',')
    if any(fmt not in choices for fmt in selected) or len(set(selected)) != len(selected):
        raise ValueError(f'expected distinct {name} formats from {",".join(choices)}')
    return [file for fmt in selected for file in choices[fmt]]


def svg_changes(before, after):
    """Report edits to named elements without attributing a child edit to every layer."""
    def index(file):
        result = {}

        def visit(node):
            key = node.get('id')
            content = (node.tag, sorted(node.items()), node.text, [visit(c) for c in node])
            if key:
                result[key] = content
                return key
            return content

        visit(ET.parse(file).getroot())
        return result

    a, b = index(before), index(after)
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def build(source, output, formats):
    if output.exists() or output.is_symlink():
        raise ValueError(f'output already exists: {output}. Choose a new directory.')
    raw = source.read_bytes()
    info = inspect_scene(json.loads(raw.decode('utf-8')))
    name = info['sceneId']
    files = exports(name, formats)
    kv = name == 'kv'
    renderer = ['render.mjs', 'kv'] if kv else ['plasma-v2/render.mjs']
    verifier = 'verify.py' if kv else 'plasma-v2/verify.py'
    with TemporaryDirectory() as temp:
        stage = Path(temp)
        (stage / 'scene.json').write_bytes(raw)
        with (stage / 'check.log').open('w') as log:
            subprocess.run(['node', *renderer, temp], cwd=ROOT, stdout=log, check=True)
        subprocess.run([sys.executable, verifier, temp], cwd=ROOT, check=True)
        if not kv:
            subprocess.run([sys.executable, 'research/visual/check.py', str(stage/'figure.svg')],
                           cwd=ROOT, check=True)
        report = json.loads((stage/'validation.json').read_bytes())
        base = ROOT/name/'figure.svg'
        info['changedSvgIds'] = svg_changes(base, stage/'figure.svg') if base.is_file() else None
        report['rebuild'] = dict(info, inputSha256=sha256(raw).hexdigest(), exported=files,
                                 reference='knowledge.md', scientificReview='Not Tested')
        (stage/'validation.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
        # Claim the destination only after rendering and verification succeed.
        output.mkdir(parents=True, exist_ok=False)
        for file in ['scene.json', 'validation.json', 'check.log', *files]:
            shutil.copyfile(stage/file, output/file)
        shutil.copyfile(ROOT/('kv' if kv else 'plasma')/'knowledge.md', output/'knowledge.md')
    print('Exported:', output, ', '.join(files))
    print('Changed mapped IDs vs template:', ', '.join(info['changedMappedIds']) or 'none')
    if info['changedSvgIds']:
        print('Changed SVG IDs vs template:', ', '.join(info['changedSvgIds']))
    print('Check fixed labels, layout and scientific claims before using this figure.')


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('--scene', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--format', help='comma-separated svg,png,html,pptx (pptx only for kv)')
    args = parser.parse_args()
    try:
        build(args.scene, args.output, args.format)
    except (ET.ParseError, ValueError, KeyError, TypeError, AttributeError, OverflowError, OSError,
            subprocess.CalledProcessError) as exc:
        parser.error(f'{args.scene}: {exc}')


if __name__ == '__main__':
    main()
