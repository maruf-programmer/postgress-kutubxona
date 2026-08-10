import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from progressions import (
    arif,
    geom,
    detect,
    an,
    sn,
    bn,
    sinf,
    pn,
)


class TestShortAPI(unittest.TestCase):
    def test_arif(self):
        p = arif(2, 3)  # 2, 5, 8, 11, 14, ...
        self.assertEqual(p.an(5), 14)
        self.assertEqual(p(5), 14)      # Callable
        self.assertEqual(p[5], 14)      # Indexing
        self.assertEqual(p.sn(10), 155) # Sum
        self.assertEqual(p.s(2, 4), 24) # 5 + 8 + 11
        self.assertEqual(p.find(14), 5) # Find index
        self.assertTrue(p.has(14))
        self.assertFalse(p.has(15))
        self.assertEqual(p[1:4], [2, 5, 8])

    def test_arif_short_funcs(self):
        self.assertEqual(an(2, 3, 5), 14)
        self.assertEqual(sn(1, 1, 10), 55)

    def test_arif_from(self):
        p1 = arif.from_terms(3, 9, 7, 21)
        self.assertEqual(p1.a1, 3)
        self.assertEqual(p1.d, 3)

        p2 = arif.from_seq([5, 8, 11, 14])
        self.assertEqual(p2.a1, 5)
        self.assertEqual(p2.d, 3)

    def test_geom(self):
        g = geom(3, 2)  # 3, 6, 12, 24, 48, ...
        self.assertEqual(g.bn(5), 48)
        self.assertEqual(g(5), 48)       # Callable
        self.assertEqual(g[5], 48)       # Indexing
        self.assertEqual(g.sn(5), 93)    # Sum
        self.assertEqual(g.pn(3), 216)   # Product: 3 * 6 * 12 = 216
        self.assertEqual(g.find(48), 5)
        self.assertTrue(g.has(48))

    def test_geom_inf_sum(self):
        g = geom(4, 0.5)
        self.assertEqual(g.sinf(), 8.0)
        self.assertEqual(sinf(4, 0.5), 8.0)

    def test_geom_short_funcs(self):
        self.assertEqual(bn(3, 2, 5), 48)
        self.assertEqual(pn(2, 3, 3), 216)

    def test_geom_from(self):
        g1 = geom.from_terms(2, 6, 4, 24)
        self.assertAlmostEqual(g1.b1, 3)
        self.assertAlmostEqual(g1.q, 2)

        g2 = geom.from_seq([2, 6, 18, 54])
        self.assertEqual(g2.b1, 2)
        self.assertEqual(g2.q, 3)

    def test_detect(self):
        res1 = detect([10, 15, 20, 25])
        self.assertIsInstance(res1, arif)
        self.assertEqual(res1.a1, 10)
        self.assertEqual(res1.d, 5)

        res2 = detect([3, 9, 27, 81])
        self.assertIsInstance(res2, geom)
        self.assertEqual(res2.b1, 3)
        self.assertEqual(res2.q, 3)

        self.assertIsNone(detect([1, 4, 12, 15]))


if __name__ == "__main__":
    unittest.main()
