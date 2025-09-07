import unittest
from geometry_lib import Rectangle, calculate_area


class TestRectangle(unittest.TestCase):

    def test_rectangle_area(self):
        rect = Rectangle(4, 5)
        self.assertEqual(rect.area(), 20)

    def test_rectangle_area_square(self):
        rect = Rectangle(3, 3)
        self.assertEqual(rect.area(), 9)

    def test_rectangle_invalid_negative_width(self):
        with self.assertRaises(ValueError):
            Rectangle(-1, 5)

    def test_rectangle_invalid_negative_height(self):
        with self.assertRaises(ValueError):
            Rectangle(4, -2)

    def test_rectangle_invalid_zero_width(self):
        with self.assertRaises(ValueError):
            Rectangle(0, 5)

    def test_rectangle_invalid_zero_height(self):
        with self.assertRaises(ValueError):
            Rectangle(4, 0)

    def test_rectangle_is_valid_true(self):
        self.assertTrue(Rectangle(4, 5).is_valid())

    def test_rectangle_string_representation(self):
        rect = Rectangle(4, 5)
        self.assertEqual(str(rect), "Rectangle(width=4, height=5)")

    def test_calculate_area_function(self):
        rect = Rectangle(3, 4)
        self.assertEqual(calculate_area(rect), 12)

    def test_rectangle_large_values(self):
        rect = Rectangle(1000, 2000)
        self.assertEqual(rect.area(), 2000000)


if __name__ == '__main__':
    unittest.main()