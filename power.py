import timeit

def power_recursive(base, exp):
    """Рекурсивно возводит в степень."""
    if exp == 0:
        return 1
    return base * power_recursive(base, exp - 1)

def power_iterative(base, exp):
    """Итеративно возводит в степень."""
    result = 1
    for _ in range(exp):
        result *= base
    return result

base = 2
exp = 100
repeats = 10000

print(f"{base}^{exp} = {power_recursive(base, exp)} (рекурсия)")
print(f"{base}^{exp} = {power_iterative(base, exp)} (итерация)")
print(f"{base}^{exp} = {base ** exp} (встроенная **)")

recursive_time = timeit.timeit(lambda: power_recursive(base, exp), number=repeats)
iterative_time = timeit.timeit(lambda: power_iterative(base, exp), number=repeats)
builtin_time = timeit.timeit(lambda: base ** exp, number=repeats)

print(f"\nСравнение для {base}^{exp} ({repeats} повторов):")
print(f"рекурсия:      {recursive_time / repeats * 1e6:.2f} мкс")
print(f"итерация:      {iterative_time / repeats * 1e6:.2f} мкс")
print(f"встроенная **: {builtin_time / repeats * 1e6:.3f} мкс")
