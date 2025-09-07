from abc import ABC, abstractmethod
from typing import Type, Dict


class Shape(ABC):
    """Абстрактный базовый класс для всех фигур"""

    @abstractmethod
    def area(self) -> float:
        """Вычисляет площадь фигуры"""
        pass

    @abstractmethod
    def is_valid(self) -> bool:
        """Проверяет, является ли фигура валидной"""
        pass


class ShapeFactory:
    """Фабрика для создания фигур без знания типа в compile-time"""

    _registry: Dict[str, Type[Shape]] = {}

    @classmethod
    def register(cls, shape_type: str, shape_class: Type[Shape]):
        """Регистрирует класс фигуры"""
        cls._registry[shape_type] = shape_class

    @classmethod
    def create_shape(cls, shape_type: str, *args, **kwargs) -> Shape:
        """Создает экземпляр фигуры по типу"""
        if shape_type not in cls._registry:
            raise ValueError(f"Неизвестный тип фигуры: {shape_type}")

        shape_class = cls._registry[shape_type]
        return shape_class(*args, **kwargs)

    @classmethod
    def get_available_shapes(cls):
        """Возвращает список доступных фигур"""
        return list(cls._registry.keys())