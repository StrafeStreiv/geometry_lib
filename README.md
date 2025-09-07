# **Geometry Library**
**Библиотека для вычисления площадей геометрических фигур с поддержкой легкого добавления новых фигур.**

## Особенности
- Вычисление площади круга по радиусу
- Вычисление площади треугольника по трем сторонам
- Проверка треугольника на прямоугольность
- Легкое добавление новых фигур
- Фабрика для создания фигур без знания типа в compile-time
- Полное покрытие юнит-тестами

## Быстрый старт
```bash
# Установка
pip install -e .

#Запуск тестов
python -m unittest discover tests -v
```
## Использование
```python
from geometry_lib import Circle, Triangle, ShapeFactory, calculate_area

# Прямое создание
circle = Circle(5)
triangle = Triangle(3, 4, 5)

print(f"Площадь круга: {circle.area():.2f}")
print(f"Площадь треугольника: {triangle.area():.2f}")
print(f"Прямоугольный: {triangle.is_right_triangle()}")

# Через фабрику
shape = ShapeFactory.create_shape('circle', 10)
area = calculate_area(shape)  # Универсальная функция
```
## Доступные фигуры
- circle - круг (радиус)
- triangle - треугольник (3 стороны)
- rectangle - прямоугольник (ширина, высота)

## Добавление новой фигуры
- Создать класс в shapes/
- Наследоваться от Shape
- Реализовать методы area() и is_valid()
- Зарегистрировать в фабрике

## Автор
StrafeStreiv