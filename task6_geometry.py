from geometry import circle_area, rectangle_area, triangle_area

print("Площади фигур:")
print(f"Круг (r = 5): {circle_area(5):.2f}")
print(f"Круг (r = 2, pi = 3.14): {circle_area(2, 3.14):.2f}")
print(f"Прямоугольник (4 x 6): {rectangle_area(4, 6):.2f}")
print(f"Треугольник (a = 8, h = 5): {triangle_area(8, 5):.2f}")

print("\nПроверка отрицательных значений:")
try:
    circle_area(-3)
except ValueError as error:
    print(f"Круг: ошибка — {error}")

try:
    rectangle_area(-2, 5)
except ValueError as error:
    print(f"Прямоугольник: ошибка — {error}")

try:
    triangle_area(4, -1)
except ValueError as error:
    print(f"Треугольник: ошибка — {error}")
