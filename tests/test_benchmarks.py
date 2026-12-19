"""Regression checks for the fixed cases, not proofs of general physical accuracy."""
from fractions import Fraction
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CASES = {c['id']: c for c in json.loads((ROOT/'benchmarks/cases.json').read_text())}


def scene(name):
    return json.loads((ROOT/name/'scene.json').read_text())


def svg(name):
    return ET.parse(ROOT/name/'figure.svg')


def check_impacts(data):
    section = data['section']
    a,b = section['opening']
    if not 0 < a < b < section['width'] or not data['ions']:
        raise ValueError('Invalid etch opening or missing ions')
    for x,y,_ in data['ions']:
        if not (a < x < b and 0 < y < section['depth']):
            raise ValueError('Ion target outside exposed floor')


def coverage(total, occupied):
    if not total > 0 or len(set(occupied)) != len(occupied):
        raise ValueError('Expected single occupancy')
    if any(i < 1 or i > total for i in occupied):
        raise ValueError('Unknown site')
    return Fraction(len(occupied), total)


class BenchmarkChecks(unittest.TestCase):
    def test_etching(self):
        ref = scene('plasma-v2')
        check_impacts(ref)
        ref['ions'][0][0] = ref['section']['opening'][0] - 1
        with self.assertRaisesRegex(ValueError, 'outside exposed'):
            check_impacts(ref)

    def test_kv_audience_consistency(self):
        engineering = scene('kv')
        executive = scene('executive')
        self.assertEqual(engineering['objects'], executive['objects'])
        self.assertEqual(engineering['shape'], executive['shape'])
        self.assertEqual(engineering['shape'], [1,8,3,64])
        ids = [row[0] for row in engineering['objects']]
        expected = [f'{step}-{key}{i}' for step in (0,1)
                    for key in ('K','V') for i in range(3+step)]
        self.assertCountEqual(ids,expected)
        text = [item.text for item in svg('kv').findall('.//{*}text')]
        for n in (3,4):
            self.assertIn(f'1 × 8 × {n} × 64',text)

    def test_cross_correlation_fixture(self):
        # Independent arithmetic for the benchmark brief. No PyTorch runtime.
        matrix = [list(range(i,i+5)) for i in range(1,26,5)]
        weights = [[1,0,-1]]*3
        def value(y,x):
            return sum(matrix[y+j][x+i]*weights[j][i] for j in range(3) for i in range(3))
        result = [[value(y,x) for x in range(0,5-3+1,2)] for y in range(0,5-3+1,2)]
        self.assertEqual(result,[[-6,-6],[-6,-6]])
        checks = ' '.join(CASES['convolution']['mustShow'])
        self.assertIn('2×2', checks)
        self.assertIn('−6', checks)

    def test_adsorption_fixture(self):
        ratio = coverage(8, [2,4,7])
        self.assertEqual(ratio, Fraction(3,8))
        self.assertIn(str(ratio),' '.join(CASES['adsorption']['mustShow']))
        for invalid in [[2,4,4], [0,2,4], [2,4,9]]:
            with self.assertRaises(ValueError):
                coverage(8,invalid)
