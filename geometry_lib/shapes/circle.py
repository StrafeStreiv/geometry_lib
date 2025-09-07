import math
from .base import Shape


class Circle(Shape):
    """Класс для представления круга"""

    def __init__(self, radius: float):
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным числом")
        self.radius = radius

    def area(self) -> float:
        """Вычисляет площадь круга"""
        return math.pi * self.radius ** 2

    def is_valid(self) -> bool:
        """Проверяет валидность круга"""
        return self.radius > 0

    def __str__(self):
        return f"Circle(radius={self.radius})"