from math_utils import add, subtract, multiply, divide, PI

a = 12
b = 4

print(f"Числа: a = {a}, b = {b}")
print(f"Сложение: {add(a, b)}")
print(f"Вычитание: {subtract(a, b)}")
print(f"Умножение: {multiply(a, b)}")
print(f"Деление: {divide(a, b):.2f}")
print(f"PI = {PI}")

print("\nДеление на ноль:")
try:
    print(divide(10, 0))
except ValueError as error:
    print(f"Ошибка: {error}")
