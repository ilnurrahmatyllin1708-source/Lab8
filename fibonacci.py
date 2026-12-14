from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    """Возвращает n-е число Фибоначчи."""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("Числа Фибоначчи с кэшированием:")
for n in [0, 1, 2, 5, 10, 20, 50, 100]:
    print(f"F({n}) = {fibonacci(n)}")

info = fibonacci.cache_info()
print(f"\nКэш: попаданий — {info.hits}, промахов — {info.misses}")
