"""Exercise the example-specific geometry conversion without installing VTK or ViennaPS."""
import unittest
from xml.etree import ElementTree as ET

from engines.viennaps.profile import chains, draw, rings


def edges(points):
    return list(zip(points, points[1:]))


class TrenchProfileTests(unittest.TestCase):
    def setUp(self):
        self.left, self.right = (-4, 0), (4, 0)
        self.si = edges([self.left, (-2,0), (-2,-3), (2,-3), (2,0), self.right,
                         (4,-4), (-4,-4), self.left])
        self.outer = edges([self.left, (-4,2), (4,2), self.right])
        self.hole = edges([(-1,0), (0,1), (1,0), (-1,0)])

    def test_hole_and_shared_interface(self):
        film = list(reversed(self.hole+self.outer))
        initial = rings({10:self.si})
        final = rings({10:self.si, 30:film})
        self.assertEqual(final['Si'], initial['Si'])
        main, hole = final['SiO2']
        self.assertIn((2,-3), main)
        self.assertNotIn((4,-4), main)
        self.assertEqual(set(hole), {(-1,0), (0,1), (1,0)})
        svg, err = draw({'initial':dict(materials=initial), 'final':dict(materials=final)})
        self.assertEqual(err, 0)
        path = ET.fromstring(svg).find(".//*[@id='final-SiO2']")
        self.assertEqual(path.get('fill-rule'), 'evenodd')
        self.assertEqual(path.get('d').count('Z'), 2)

    def test_open_substrate_or_missing_interface(self):
        for invalid in [{10:self.si[:-1]}, {10:self.si, 30:self.outer[1:]},
                        {10:self.si, 99:self.outer}, {10:self.si, 30:self.hole}]:
            with self.assertRaises(ValueError):
                rings(invalid)

    def test_reject_broken_edges(self):
        for invalid in [[(1,1)], [(1,2),(2,1)], [(1,2),(1,3),(1,4)]]:
            with self.assertRaises(ValueError):
                list(chains(invalid))
