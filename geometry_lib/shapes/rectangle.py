from .base import Shape


class Rectangle(Shape):
    """Класс для представления прямоугольника"""

    def __init__(self, width: float, height: float):
        if width <= 0 or height <= 0:
            raise ValueError("Ширина и высота должны быть положительными числами")
        self.width = width
        self.height = height

    def area(self) -> float:
        """Вычисляет площадь прямоугольника"""
        return self.width * self.height

    def is_valid(self) -> bool:
        """Проверяет валидность прямоугольника"""
        return self.width > 0 and self.height > 0

    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"