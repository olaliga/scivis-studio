"""SCV-003. Read-only projections of two native examples. No renderer writes."""
import argparse
from copy import deepcopy
import json
import math
from pathlib import Path
import re

VERSION = '0.1.0'
ROOT = Path(__file__).resolve().parents[1]


def _numbers(values):
    if not all(type(n) in (int, float) and math.isfinite(n) for n in values):
        raise ValueError('expected finite numeric coordinates')
    return list(values)


def _box(x, y, z, w, d, h):
    size = _numbers([w, d, h])
    if min(size) <= 0:
        raise ValueError('non-positive extent')
    return dict(position=_numbers([x, y, z]), size=size, unit='drawing units')


def _plasma(s):
    if s.get('units') != 'drawing units':
        raise ValueError('expected drawing units')
    section = s['section']
    w, d, floor, relief, mask = _numbers([section[k] for k in
                                          ('width', 'depth', 'floor', 'relief', 'mask')])
    a, b = _numbers(section['opening'])
    if not 0 < a < b < w:
        raise ValueError('invalid opening')

    def slab(name, material, geometry, support=None):
        return dict(id=name, type='slab', layer='Materials', geometry=geometry,
                    style=dict(paletteKey=material), scientificProperties=dict(material=material),
                    relationships=[dict(kind='on', target=support)] if support else [])

    yield slab('base', 'silicon', _box(0, 0, 0, w, d, floor))
    for side, x, width in [('left', 0, a), ('right', b, w-b)]:
        yield slab(side, 'silicon', _box(x, 0, floor, width, d, relief), 'base')
        yield slab('mask-'+side, 'mask', _box(x, 0, floor+relief, width, d, mask), side)
    if not s['ions']:
        raise ValueError('missing argon impacts')
    for i, point in enumerate(s['ions']):
        x, y, top = _numbers(point)
        if not a < x < b or not 0 < y < d:
            raise ValueError('argon impact outside exposed floor')
        yield dict(id=f'argon-{i}', type='impact', layer='Flux',
                   geometry=dict(position=[x, y, floor], unit='drawing units',
                                 screenTop=dict(value=top, unit='px')),
                   style=dict(paletteKey='argon'), scientificProperties=dict(species='Ar+'),
                   relationships=[dict(kind='hits', target='base')])


def _kv(s):
    batch, heads, tokens, dim = s['shape']
    if tokens != 3 or any(type(n) != int or n <= 0 for n in s['shape']):
        raise ValueError('expected positive B,H,T,D and T=3 for the fixed renderer')
    expected = {f'{step}-{kind}{i}' for step in (0, 1)
                for kind in 'KV' for i in range(tokens+step)}
    for row in s['objects']:
        name, key, *coords = row
        if name not in expected:
            raise ValueError(f'duplicate or unexpected cache id {name}')
        expected.remove(name)
        step, kind, index = int(name[0]), name[2], int(name[3:])
        if key != ('product' if index == tokens else {'K': 'ion', 'V': 'neutral'}[kind]):
            raise ValueError(f'unexpected palette key for {name}')
        reuse = step == 1 and index < tokens
        yield dict(id=name, type='cache-slot', layer='Solids', geometry=_box(*coords),
                   style=dict(paletteKey=key),
                   scientificProperties=dict(tensor=kind, tokenIndex=index,
                                             cacheShape=[batch, heads, tokens+step, dim]),
                   relationships=[dict(kind='reuses', target='0'+name[1:])] if reuse else [])
    if expected:
        raise ValueError('missing cache slots')


def adapt(native):
    """Return a detached view. Preserve unmodelled metadata for native renderers."""
    s = deepcopy(native)
    name = s.get('sceneId')
    if name == 'plasma-v2' and 'schemaVersion' not in s:
        objects, domain, kind = list(_plasma(s)), 'semiconductor', s['classification']
    elif name == 'kv' and s.get('schemaVersion') == '0.1.0':
        objects, domain, kind = list(_kv(s)), 'ai', s['dataClassification']
    else:
        raise ValueError('unsupported native scene or version')
    if kind != 'conceptual' or s.get('audience', 'engineering') != 'engineering':
        raise ValueError('only conceptual engineering examples supported')
    camera = s.get('camera')
    if not isinstance(camera, dict) or len(_numbers(camera['origin'])) != 2 or _numbers(
            [camera['scale'], camera['azimuth'], camera['elevation']])[0] <= 0:
        raise ValueError('invalid camera')
    for node in objects:
        key = node['style']['paletteKey']
        colors = s['palette'][key]
        if name == 'kv':
            colors = ['#'+colors]
        if not isinstance(colors, list) or len(colors) != (1 if name == 'kv' else 3) or not all(
                re.fullmatch('#[0-9a-fA-F]{6}', c) for c in colors):
            raise ValueError('invalid palette')
        node['style']['colors'] = deepcopy(colors)
        node.update(domain=domain, provenance=f'{name}/scene.json', editableProperties=[])
    return dict(schemaVersion=VERSION, sceneId=name, audience='engineering', domain=domain,
                dataClassification=kind, objects=objects, native=s)


def validate(graph):
    """Check cross-object constraints and consistency with the read-only projection."""
    nodes = graph['objects']
    ids = {n['id'] for n in nodes}
    if len(ids) != len(nodes):
        raise ValueError('duplicate object id')
    for node in nodes:
        for edge in node['relationships']:
            if edge['target'] not in ids:
                raise ValueError('dangling relationship')
        geometry = node['geometry']
        if geometry.get('unit') != 'drawing units':
            raise ValueError('missing or incorrect geometry unit')
        if 'screenTop' in geometry and geometry['screenTop'].get('unit') != 'px':
            raise ValueError('missing or incorrect screen unit')
    # Reject edits to the view rather than silently discarding them on export.
    baseline = adapt(graph['native'])
    if json.dumps(graph, sort_keys=True, allow_nan=False) != json.dumps(baseline, sort_keys=True, allow_nan=False):
        raise ValueError('graph differs from native projection')


def restore(graph):
    validate(graph)
    return deepcopy(graph['native'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('example', choices=('plasma-v2', 'kv'))
    args = parser.parse_args()
    try:
        graph = adapt(json.loads((ROOT/args.example/'scene.json').read_text(encoding='utf-8')))
        validate(graph)
        print(json.dumps(graph, indent=2, ensure_ascii=False))
    except (KeyError, TypeError, ValueError) as exc:
        parser.error(str(exc))
