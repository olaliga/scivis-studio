import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.render_scene import ROOT, build, exports, inspect_scene, svg_changes


def load(name):
    return json.loads((ROOT/name/'scene.json').read_bytes())


class RebuildTests(unittest.TestCase):
    def test_changes(self):
        for name, key, color, expected in [
                ('kv', 'product', '7A43D6', ['1-K3', '1-V3']),
                ('plasma-v2', 'mask', ['#e5dcff','#a690ea','#574297'], ['mask-left','mask-right'])]:
            scene = load(name)
            self.assertEqual(inspect_scene(scene)['changedMappedIds'], [])
            scene['palette'][key] = color
            report = inspect_scene(scene)
            self.assertEqual(report['changedMappedIds'], expected)
            self.assertEqual(report['changedFields'], ['palette'])

    def test_bad_palette_and_notes(self):
        for name, key in [('kv','mask'),('plasma-v2','chlorine')]:
            scene = load(name)
            scene['palette'][key] = 'unusable'
            with self.assertRaisesRegex(ValueError, key):
                inspect_scene(scene)
        scene = load('kv')
        scene['notes'][0][0] = 'unknown'
        with self.assertRaisesRegex(ValueError, 'notes'):
            inspect_scene(scene)

    def test_selection(self):
        self.assertEqual(exports('plasma-v2','png'), ['figure.png','art.png'])
        self.assertEqual(exports('kv','html,svg'), ['preview.html','figure.svg'])
        for fmt in ['pptx','pdf','svg,svg','', 'svg,../']:
            with self.assertRaises(ValueError):
                exports('plasma-v2',fmt)

    def test_refuse_invalid_input_or_output_before_render(self):
        with TemporaryDirectory() as temp:
            source = Path(temp)/'scene.json'
            source.write_text('{"sceneId":"unsupported"}')
            with self.assertRaisesRegex(ValueError, 'already exists'):
                build(source, Path(temp), None)
            output = Path(temp)/'out'
            with self.assertRaisesRegex(ValueError, 'sceneId'):
                build(source, output, None)
            self.assertFalse(output.exists())
            self.assertEqual(source.read_text(), '{"sceneId":"unsupported"}')

    def test_accent_changes_include_legend_and_decode_labels(self):
        from io import BytesIO
        svg = (ROOT/'kv/figure.svg').read_bytes()
        edited = svg.replace(b'#C95720', b'#7A43D6')
        self.assertEqual(svg_changes(BytesIO(svg), BytesIO(edited)),
                         ['1-K3', '1-V3', 'mark-13', 'text-14', 'text-35'])
