from geometry_lib import Circle, Triangle, Rectangle, ShapeFactory, calculate_area


def main():
    print("Демонстрация работы geometry_lib")
    print("=" * 40)

    # Прямое создание фигур
    circle = Circle(5)
    triangle = Triangle(3, 4, 5)
    rectangle = Rectangle(4, 5)

    print("Прямое создание фигур:")
    print(f"Круг: {circle}, площадь: {circle.area():.2f}")
    print(f"Треугольник: {triangle}, площадь: {triangle.area():.2f}")
    print(f"Прямоугольник: {rectangle}, площадь: {rectangle.area():.2f}")
    print(f"Треугольник прямоугольный: {triangle.is_right_triangle()}")

    print("\nИспользование фабрики:")
    # Создание через фабрику (без знания типа в compile-time)
    shapes_to_create = [
        ('circle', 10),
        ('triangle', (6, 8, 10)),
        ('rectangle', (3, 7))
    ]

    for shape_type, params in shapes_to_create:
        if shape_type == 'circle':
            shape = ShapeFactory.create_shape(shape_type, params)
        else:
            shape = ShapeFactory.create_shape(shape_type, *params)

        print(f"{shape_type}: {shape}, площадь: {calculate_area(shape):.2f}")
        if hasattr(shape, 'is_right_triangle'):
            print(f"  Прямоугольный: {shape.is_right_triangle()}")

    print(f"\nДоступные фигуры: {ShapeFactory.get_available_shapes()}")


if __name__ == "__main__":
    main()