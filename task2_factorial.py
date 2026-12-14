def factorial(n):
    """Рекурсивно вычисляет факториал."""
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("Факториалы чисел:")
for number in range(0, 11):
    print(f"{number}! = {factorial(number)}")
print(f"20! = {factorial(20)}")
