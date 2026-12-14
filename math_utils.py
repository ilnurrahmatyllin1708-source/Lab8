"""Математические функции."""

PI = 3.1415926535

def add(a, b):
    """Возвращает сумму."""
    return a + b

def subtract(a, b):
    """Возвращает разность."""
    return a - b

def multiply(a, b):
    """Возвращает произведение."""
    return a * b

def divide(a, b):
    """Делит a на b."""
    if b == 0:
        raise ValueError("Деление на ноль")
    return a / b
