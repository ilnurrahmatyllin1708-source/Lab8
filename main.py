import runpy
from pathlib import Path
from geometry import circle_area, rectangle_area, triangle_area

base = Path(__file__).parent

def show_geometry_errors():
    """Проверяет обработку ошибок модуля geometry в главном меню."""
    checks = [
        ("Круг (r = 2)", circle_area, (2,)),
        ("Круг (r = -3)", circle_area, (-3,)),
        ("Прямоугольник (-2 x 5)", rectangle_area, (-2, 5)),
        ("Треугольник (a = 4, h = -1)", triangle_area, (4, -1)),
    ]
    print("Проверка обработки ошибок geometry:")
    for title, function, args in checks:
        try:
            area = function(*args)
            print(f"{title}: площадь = {area:.2f}")
        except ValueError as error:
            print(f"{title}: ошибка — {error}")

tasks = {
    "1": ("Проверка простого числа", "task1_prime.py"),
    "2": ("Факториал", "task2_factorial.py"),
    "3": ("Математические функции", "task3_math.py"),
    "4": ("Рекурсивные алгоритмы", "task4_recursion.py"),
    "5": ("Простые и совершенные числа", "task5_numbers.py"),
    "6": ("Площади фигур", "task6_geometry.py"),
    "7": ("Сравнение возведения в степень", "power.py"),
    "8": ("Числа Фибоначчи с мемоизацией", "fibonacci.py"),
    "9": ("Сортировка строк лямбдой", "lambda_sort.py"),
    "10": ("Обработка ошибок geometry", show_geometry_errors),
}

print("Меню:")
for key, (title, action) in tasks.items():
    print(f"{key} — {title}")
print("0 — выход")

while True:
    choice = input("\nВыберите пункт: ").strip()
    if choice == "0":
        print("Выход из программы.")
        break
    if choice in tasks:
        title, action = tasks[choice]
        print(f"\n--- {title} ---")
        try:
            if callable(action):
                action()
            else:
                runpy.run_path(str(base / action))
        except Exception as error:
            print(f"Ошибка: {error}")
    else:
        print("Ошибка: такого пункта нет")
