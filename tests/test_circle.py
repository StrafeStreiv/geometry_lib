import unittest
import math
from geometry_lib import Circle, calculate_area


class TestCircle(unittest.TestCase):

    def test_circle_area(self):
        circle = Circle(5)
        self.assertAlmostEqual(circle.area(), math.pi * 25)

    def test_circle_area_zero(self):
        with self.assertRaises(ValueError):
            Circle(0)

    def test_circle_negative_radius(self):
        with self.assertRaises(ValueError):
            Circle(-1)

    def test_circle_is_valid(self):
        self.assertTrue(Circle(5).is_valid())

    def test_circle_string_representation(self):
        circle = Circle(7)
        self.assertEqual(str(circle), "Circle(radius=7)")

    def test_calculate_area_function(self):
        circle = Circle(3)
        self.assertAlmostEqual(calculate_area(circle), math.pi * 9)

    def test_circle_precision(self):
        circle = Circle(1)
        self.assertAlmostEqual(circle.area(), math.pi, places=6)


if __name__ == '__main__':
    unittest.main()