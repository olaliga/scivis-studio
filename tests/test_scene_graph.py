import json
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

from scripts.scene_graph import adapt, restore, validate, VERSION

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT/name/'scene.json').read_text(encoding='utf-8'))


class SceneTests(unittest.TestCase):
    def test_round_trip_and_svg_layers(self):
        schema = json.loads((ROOT/'schemas/scene.schema.json').read_text())
        self.assertEqual(schema['properties']['schemaVersion']['const'], VERSION)
        for name, count in [('plasma-v2', 11), ('kv', 14)]:
            raw = load(name)
            raw['extraRendererData'] = {'unknown': [42]}
            graph = adapt(raw)
            self.assertEqual(len(graph['objects']), count)
            self.assertEqual(restore(json.loads(json.dumps(graph))), raw)
            svg = ET.parse(ROOT/name/'figure.svg')
            for node in graph['objects']:
                layer = svg.find(f".//*[@id='{node['layer']}']")
                self.assertIsNotNone(layer.find(f".//*[@id='{node['id']}']"))
            raw['extraRendererData']['unknown'].clear()
            self.assertEqual(restore(graph)['extraRendererData']['unknown'], [42])

    def test_native_geometry_and_reuse(self):
        raw = load('plasma-v2')
        plasma = {n['id']: n for n in adapt(raw)['objects']}
        self.assertEqual(plasma['mask-right']['geometry']['position'], [475, 0, 162])
        self.assertEqual(plasma['argon-0']['geometry']['position'], [215, 273, 100])
        self.assertEqual(plasma['argon-0']['geometry']['screenTop'], dict(value=185, unit='px'))
        kv = {n['id']: n for n in adapt(load('kv'))['objects']}
        self.assertEqual(kv['1-K2']['relationships'], [dict(kind='reuses', target='0-K2')])
        self.assertEqual(kv['1-V3']['relationships'], [])
        self.assertEqual(kv['1-V3']['scientificProperties']['cacheShape'], [1, 8, 4, 64])

    def test_reject_duplicate_and_dangling(self):
        graph = adapt(load('kv'))
        graph['objects'][0]['id'] = '0-K1'
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            validate(graph)
        graph = adapt(load('plasma-v2'))
        graph['objects'][-1]['relationships'][0]['target'] = 'missing'
        with self.assertRaisesRegex(ValueError, 'dangling'):
            validate(graph)

    def test_reject_missing_and_mixed_units(self):
        raw = load('plasma-v2')
        del raw['units']
        with self.assertRaisesRegex(ValueError, 'unit'):
            adapt(raw)
        graph = adapt(load('plasma-v2'))
        geom = graph['objects'][-1]['geometry']
        geom['screenTop']['unit'] = 'nm'
        with self.assertRaisesRegex(ValueError, 'screen unit'):
            validate(graph)
        del geom['unit']
        with self.assertRaisesRegex(ValueError, 'geometry unit'):
            validate(graph)

    def test_refuse_unsupported_scene_and_view_edits(self):
        with self.assertRaisesRegex(ValueError, 'unsupported'):
            adapt(load('executive'))
        graph = adapt(load('kv'))
        graph['objects'][0]['geometry']['size'][0] += 5
        with self.assertRaisesRegex(ValueError, 'differs'):
            restore(graph)

    def test_native_geometry_and_version_errors(self):
        for key, value in [('schemaVersion', '9'), ('camera', None), ('ions', []),
                           ('ions', [[0, 1, 20]])]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                adapt({**load('plasma-v2'), key: value})
        raw = load('plasma-v2')
        raw['section']['mask'] = 0
        with self.assertRaisesRegex(ValueError, 'extent'):
            adapt(raw)
        raw = load('kv')
        raw['objects'][0][1] = 'neutral'
        with self.assertRaisesRegex(ValueError, 'palette key'):
            adapt(raw)
