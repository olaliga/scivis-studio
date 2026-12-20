import json
import unittest
from xml.etree import ElementTree as ET

from research.visual.check import BASELINE, PLAN, ROOT, check


class EtchingReview(unittest.TestCase):
    def setUp(self):
        self.svg = ET.parse(BASELINE).getroot()

    def test_plan(self):
        cases = json.loads((ROOT/'benchmarks/cases.json').read_text(encoding='utf-8'))
        case = next(c for c in cases if c['id'] == PLAN['case'])
        self.assertEqual(case['mustShow'], [s['claim'] for s in PLAN['readingOrder']])
        self.assertEqual(case['knowledge'], PLAN['knowledge'])
        for ref in PLAN['references']:
            self.assertTrue((ROOT/ref['file']).is_file())
        self.assertEqual(check(self.svg), [])

    def test_reversed_ion(self):
        head = self.svg.find(".//*[@id='argon-2']/{*}path[@transform]")
        head.set('transform', head.get('transform').replace('rotate(0)', 'rotate(180)'))
        self.assertEqual(check(self.svg), ['arrow direction: argon-2'])

    def test_clipped_label_and_window(self):
        self.svg.find(".//*[@id='Labels']/{*}text").set('x', '-10')
        self.svg.find(".//*[@id='window']/{*}circle").set('cx', '1490')
        self.assertCountEqual(check(self.svg),
                              ['label anchor outside viewBox: Labels/text[1] (Cl radicals)', 'clipped: window'])

    def test_missing_mask(self):
        self.svg.find(".//*[@id='mask-left']").set('id', 'other')
        self.assertEqual(check(self.svg), ['missing: mask-left'])

    def test_reversed_exit(self):
        head = self.svg.find(".//*[@id='exit']/{*}path[@transform]")
        head.set('transform', head.get('transform').replace('rotate(-123)', 'rotate(57)'))
        self.assertEqual(check(self.svg), ['arrow direction: exit'])

    def test_missing_viewbox(self):
        self.svg.attrib.pop('viewBox')
        self.assertIn('unsupported SVG geometry', check(self.svg)[0])
