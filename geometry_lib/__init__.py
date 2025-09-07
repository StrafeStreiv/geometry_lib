from .shapes.base import Shape, ShapeFactory
from .shapes.circle import Circle
from .shapes.triangle import Triangle
from .shapes.rectangle import Rectangle

# Регистрация фигур в фабрике
ShapeFactory.register('circle', Circle)
ShapeFactory.register('triangle', Triangle)
ShapeFactory.register('rectangle', Rectangle)

__all__ = [
    'Shape',
    'ShapeFactory',
    'Circle',
    'Triangle',
    'Rectangle',
    'calculate_area'
]

def calculate_area(shape: Shape) -> float:
    """Универсальная функция для вычисления площади любой фигуры"""
    if not shape.is_valid():
        raise ValueError("Фигура невалидна")
    return shape.area()