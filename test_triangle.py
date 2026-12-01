import unittest

import triangle

class TriangleTestCase(unittest.TestCase):
    def test_area_integer_dimensions(self):
        res = triangle.area(6, 4)
        self.assertEqual(res, 12)

    def test_area_fractional_dimensions(self):
        res = triangle.area(2.5, 1.5)
        self.assertAlmostEqual(res, 1.875)

    def test_area_zero_height(self):
        res = triangle.area(6, 0)
        self.assertEqual(res, 0)

    def test_perimetr_different_sides(self):
        res = triangle.perimetr(3, 4, 5)
        self.assertEqual(res, 12)

    def test_perimetr_fractional_sides(self):
        res = triangle.perimetr(1.5, 2.5, 3.5)
        self.assertAlmostEqual(res, 7.5)

    def test_side_equality_all_equal(self):
        res = triangle.SideEqualityCheck(5, 5, 5)
        self.assertIs(res, True)

    def test_side_equality_only_two_equal(self):
        for sides in ((5, 5, 3), (5, 3, 5), (3, 5, 5)):
            with self.subTest(sides=sides):
                res = triangle.SideEqualityCheck(*sides)
                self.assertIs(res, False)

    def test_side_equality_all_different(self):
        res = triangle.SideEqualityCheck(3, 4, 5)
        self.assertIs(res, False)
