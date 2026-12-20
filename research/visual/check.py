"""Read-only structural checks for the untransformed plasma-v2 SVG template."""
import argparse
import json
import math
from pathlib import Path
import re
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PLAN = json.loads((HERE/'etching.json').read_text(encoding='utf-8'))
BASELINE = ROOT/'plasma-v2/figure.svg'


def check(svg):
    """Return findings for the annotated template. Reject unsupported geometry."""
    try:
        return _check(svg)
    except (KeyError, ValueError, OverflowError) as exc:
        return [f'unsupported SVG geometry: {exc}']


def _check(svg):
    issues = []
    nodes = {}
    for elem in svg.iter():
        if elem.get('transform') and elem.tag.rsplit('}', 1)[-1] in ('svg','g','text','circle'):
            issues.append(f'unsupported transform: {elem.get("id", elem.tag)}')
        key = elem.get('id')
        if key:
            if key in nodes:
                issues.append(f'duplicate: {key}')
            nodes[key] = elem
    for step in PLAN['readingOrder']:
        for key in step['objects']:
            if key not in nodes:
                issues.append(f'missing: {key}')

    # The template triangle points down (+y) before rotation in SVG coordinates.
    for key, group in nodes.items():
        if not (key.startswith('argon-') or key == 'exit'):
            continue
        heads = group.findall('./{*}path[@transform]')
        transform = heads[0].get('transform') if len(heads) == 1 else ''
        angle = re.fullmatch(r'translate\([^)]+\) rotate\((-?\d+(?:\.\d+)?)\)', transform)
        if not angle or heads[0].get('d') != 'M0 0L-8 -21L0 -17L8 -21Z':
            issues.append(f'unsupported arrow: {key}')
            continue
        dy = math.cos(math.radians(float(angle[1])))
        if (key == 'exit' and dy >= -1e-6) or (key != 'exit' and dy <= 1e-6):
            issues.append(f'arrow direction: {key}')

    x, y, w, h = map(float, svg.attrib['viewBox'].split())
    if not svg.findall(".//*[@id='Labels']/{*}text"):
        issues.append('missing: Labels text')
    # Most labels have no native ID. Use the layer and its text index as a locator.
    locations = {text: f'{layer}/text[{index}]'
                 for layer in ('Labels', 'Detail') if layer in nodes
                 for index, text in enumerate(nodes[layer].findall('.//{*}text'), 1)}
    for label in svg.findall('.//{*}text'):
        if not (x <= float(label.attrib['x']) < x+w and y <= float(label.attrib['y']) < y+h):
            locator = label.get('id') or locations.get(label, 'text')
            issues.append(f'label anchor outside viewBox: {locator} ({label.text})')
    for circle in svg.findall(".//*[@id='window']/{*}circle"):
        cx, cy, r = (float(circle.attrib[k]) for k in ('cx','cy','r'))
        if not (r > 0 and x+r <= cx <= x+w-r and y+r <= cy <= y+h-r):
            issues.append('clipped: window')
    if len(svg.findall(".//*[@id='window']/{*}circle")) != 1:
        issues.append('unsupported clip: window')
    return issues


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('svg', type=Path, nargs='?', default=BASELINE)
    args = parser.parse_args()
    try:
        errors = check(ET.parse(args.svg).getroot())
    except (OSError, ET.ParseError) as exc:
        errors = [str(exc)]
    print(json.dumps(dict(structure='Failed' if errors else 'Passed', issues=errors,
                          pixelReview='Not Tested', expertReview='Not Tested'), ensure_ascii=False))
    raise SystemExit(int(bool(errors)))
