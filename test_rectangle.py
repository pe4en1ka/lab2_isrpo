import unittest

import rectangle

class RectangleTestCase(unittest.TestCase):
    def test_area_different_sides(self):
        res = rectangle.area(3, 4)
        self.assertEqual(res, 12)

    def test_area_square(self):
        res = rectangle.area(10, 10)
        self.assertEqual(res, 100)

    def test_area_fractional_sides(self):
        res = rectangle.area(2.5, 1.5)
        self.assertAlmostEqual(res, 3.75)

    def test_area_zero_side(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)

    def test_perimetr_different_sides(self):
        res = rectangle.perimetr(3, 4)
        self.assertEqual(res, 14)

    def test_perimetr_zero_side(self):
        res = rectangle.perimetr(10, 0)
        self.assertEqual(res, 20)
