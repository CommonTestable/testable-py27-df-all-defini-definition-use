# -*- coding: utf-8 -*-
import unittest, pkg.core as m

class Test(unittest.TestCase):
    def test_add(self):  self.assertEqual(m.compute(2, 3, 'add'), 5)
    def test_mul(self):  self.assertEqual(m.compute(2, 3, 'mul'), 6)
    def test_pow(self):  self.assertEqual(m.compute(2, 3, 'pow'), 8)
    def test_avg(self):  self.assertAlmostEqual(m.average([1,2,3]), 2.0)
    def test_avg_empty(self): self.assertEqual(m.average([]), 0.0)
if __name__ == '__main__': unittest.main()
