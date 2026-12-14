"""Площади геометрических фигур."""

def circle_area(radius, pi=3.1415926535):
    """Возвращает площадь круга."""
    if radius < 0:
        raise ValueError("Радиус не может быть отрицательным")
    return pi * radius ** 2

def rectangle_area(length, width):
    """Возвращает площадь прямоугольника."""
    if length < 0 or width < 0:
        raise ValueError("Стороны не могут быть отрицательными")
    return length * width

def triangle_area(base, height):
    """Возвращает площадь треугольника."""
    if base < 0 or height < 0:
        raise ValueError("Основание и высота не могут быть отрицательными")
    return base * height / 2
