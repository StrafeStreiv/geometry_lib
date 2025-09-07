import unittest
import math
from geometry_lib import Triangle, calculate_area


class TestTriangle(unittest.TestCase):

    def test_triangle_area_right(self):
        triangle = Triangle(3, 4, 5)
        self.assertAlmostEqual(triangle.area(), 6.0)

    def test_triangle_area_equilateral(self):
        triangle = Triangle(2, 2, 2)
        expected_area = math.sqrt(3)  # (√3/4)*a² для равностороннего
        self.assertAlmostEqual(triangle.area(), expected_area, places=6)

    def test_triangle_right_angle_true(self):
        triangle = Triangle(3, 4, 5)
        self.assertTrue(triangle.is_right_triangle())

    def test_triangle_right_angle_false(self):
        triangle = Triangle(2, 3, 4)
        self.assertFalse(triangle.is_right_triangle())

    def test_triangle_right_angle_precision(self):
        triangle = Triangle(5, 12, 13)
        self.assertTrue(triangle.is_right_triangle())

    def test_triangle_invalid_sides_too_long(self):
        with self.assertRaises(ValueError):
            Triangle(1, 2, 10)

    def test_triangle_invalid_negative_side(self):
        with self.assertRaises(ValueError):
            Triangle(-1, 2, 3)

    def test_triangle_invalid_zero_side(self):
        with self.assertRaises(ValueError):
            Triangle(0, 2, 3)

    def test_triangle_perimeter(self):
        triangle = Triangle(3, 4, 5)
        self.assertEqual(triangle.perimeter(), 12)

    def test_triangle_is_valid_true(self):
        self.assertTrue(Triangle(3, 4, 5).is_valid())

    def test_triangle_string_representation(self):
        triangle = Triangle(3, 4, 5)
        self.assertEqual(str(triangle), "Triangle(a=3, b=4, c=5)")

    def test_calculate_area_function(self):
        triangle = Triangle(3, 4, 5)
        self.assertAlmostEqual(calculate_area(triangle), 6.0)

    def test_triangle_side_ordering(self):
        # Площадь не должна зависеть от порядка сторон
        triangle1 = Triangle(3, 4, 5)
        triangle2 = Triangle(4, 5, 3)
        triangle3 = Triangle(5, 3, 4)

        self.assertAlmostEqual(triangle1.area(), triangle2.area())
        self.assertAlmostEqual(triangle1.area(), triangle3.area())


if __name__ == '__main__':
    unittest.main()