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

def is_perfect(n):
    """Проверяет, является ли число совершенным."""
    if n < 2:
        return False
    total = 1
    i = 2
    while i * i <= n:
        if n % i == 0:
            total += i
            if i != n // i:
                total += n // i
        i += 1
    return total == n

def factorize(n):
    """Раскладывает число на простые множители."""
    if n < 2:
        return [n]
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors

print("Проверка чисел на простоту:")
for number in [2, 17, 21, 29, 97]:
    if is_prime(number):
        print(f"{number} — простое число")
    else:
        print(f"{number} — составное число")

print("\nПроверка совершенных чисел:")
for number in [6, 12, 28, 496]:
    if is_perfect(number):
        print(f"{number} — совершенное число")
    else:
        print(f"{number} — не является совершенным числом")

print("\nРазложение на простые множители:")
for number in [12, 97, 360, 1001]:
    factors = factorize(number)
    text = " * ".join(str(value) for value in factors)
    print(f"{number} = {text}")
