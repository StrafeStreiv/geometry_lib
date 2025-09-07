import math
from .base import Shape


class Triangle(Shape):
    """Класс для представления треугольника"""

    def __init__(self, a: float, b: float, c: float):
        sides = [a, b, c]
        if any(side <= 0 for side in sides):
            raise ValueError("Все стороны должны быть положительными числами")
        if not self._is_triangle_valid(a, b, c):
            raise ValueError("Треугольник с такими сторонами не существует")

        self.a = a
        self.b = b
        self.c = c
        self.sides = sorted([a, b, c])

    def area(self) -> float:
        """Вычисляет площадь треугольника по формуле Герона"""
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self) -> float:
        """Вычисляет периметр треугольника"""
        return self.a + self.b + self.c

    def is_right_triangle(self, tolerance: float = 1e-6) -> bool:
        """Проверяет, является ли треугольник прямоугольным"""
        a2, b2, c2 = [side ** 2 for side in self.sides]
        return abs(a2 + b2 - c2) < tolerance

    def is_valid(self) -> bool:
        """Проверяет валидность треугольника"""
        return self._is_triangle_valid(self.a, self.b, self.c)

    def _is_triangle_valid(self, a: float, b: float, c: float) -> bool:
        """Проверяет, могут ли стороны образовать треугольник"""
        return (a + b > c) and (a + c > b) and (b + c > a)

    def __str__(self):
        return f"Triangle(a={self.a}, b={self.b}, c={self.c})"