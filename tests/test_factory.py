import unittest
from geometry_lib import ShapeFactory, calculate_area, Circle, Triangle, Rectangle


class TestShapeFactory(unittest.TestCase):

    def test_create_circle(self):
        circle = ShapeFactory.create_shape('circle', 5)
        self.assertIsInstance(circle, Circle)
        self.assertEqual(str(circle), "Circle(radius=5)")
        self.assertAlmostEqual(circle.area(), 78.53981633974483)

    def test_create_triangle(self):
        triangle = ShapeFactory.create_shape('triangle', 3, 4, 5)
        self.assertIsInstance(triangle, Triangle)
        self.assertEqual(str(triangle), "Triangle(a=3, b=4, c=5)")
        self.assertAlmostEqual(triangle.area(), 6.0)

    def test_create_rectangle(self):
        rect = ShapeFactory.create_shape('rectangle', 4, 5)
        self.assertIsInstance(rect, Rectangle)
        self.assertEqual(str(rect), "Rectangle(width=4, height=5)")
        self.assertEqual(rect.area(), 20)

    def test_unknown_shape(self):
        with self.assertRaises(ValueError) as context:
            ShapeFactory.create_shape('hexagon', 1, 2, 3, 4, 5, 6)
        self.assertIn("Неизвестный тип фигуры: hexagon", str(context.exception))

    def test_get_available_shapes(self):
        shapes = ShapeFactory.get_available_shapes()
        expected_shapes = ['circle', 'triangle', 'rectangle']
        self.assertEqual(set(shapes), set(expected_shapes))
        self.assertEqual(len(shapes), 3)

    def test_calculate_area_with_factory_circle(self):
        circle = ShapeFactory.create_shape('circle', 3)
        self.assertAlmostEqual(calculate_area(circle), 28.274333882308138)

    def test_calculate_area_with_factory_triangle(self):
        triangle = ShapeFactory.create_shape('triangle', 3, 4, 5)
        self.assertAlmostEqual(calculate_area(triangle), 6.0)

    def test_calculate_area_with_factory_rectangle(self):
        rect = ShapeFactory.create_shape('rectangle', 3, 4)
        self.assertEqual(calculate_area(rect), 12)

    def test_factory_shape_validity(self):
        circle = ShapeFactory.create_shape('circle', 5)
        triangle = ShapeFactory.create_shape('triangle', 3, 4, 5)
        rect = ShapeFactory.create_shape('rectangle', 4, 5)

        self.assertTrue(circle.is_valid())
        self.assertTrue(triangle.is_valid())
        self.assertTrue(rect.is_valid())

    def test_factory_with_keyword_args(self):
        # Тестируем создание с именованными параметрами
        circle = ShapeFactory.create_shape('circle', radius=5)
        self.assertEqual(circle.radius, 5)

        rect = ShapeFactory.create_shape('rectangle', width=4, height=5)
        self.assertEqual(rect.width, 4)
        self.assertEqual(rect.height, 5)


if __name__ == '__main__':
    unittest.main()