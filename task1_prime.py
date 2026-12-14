def is_prime(n):
    """Проверяет, является ли число простым."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

numbers = [1, 2, 3, 4, 5, 17, 21, 29, 97, 100]
print("Проверка чисел на простоту:")
for number in numbers:
    if is_prime(number):
        print(f"{number} — простое число")
    else:
        print(f"{number} — не является простым числом")
