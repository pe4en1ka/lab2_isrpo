import unittest

import circle

class CircleTestCase(unittest.TestCase):
    def test_area_integer_radius(self):
        res = circle.area(2)
        self.assertAlmostEqual(res, 12.566370614359172)

    def test_area_fractional_radius(self):
        res = circle.area(0.5)
        self.assertAlmostEqual(res, 0.7853981633974483)

    def test_perimetr_integer_radius(self):
        res = circle.perimetr(3)
        self.assertAlmostEqual(res, 18.84955592153876)

    def test_perimetr_fractional_radius(self):
        res = circle.perimetr(0.5)
        self.assertAlmostEqual(res, 3.141592653589793)

    def test_zero_radius(self):
        self.assertEqual(circle.area(0), 0)
        self.assertEqual(circle.perimetr(0), 0)
