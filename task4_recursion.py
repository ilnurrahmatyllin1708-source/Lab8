def sum_digits(n):
    """Рекурсивно считает сумму цифр."""
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)

def reverse_string(text):
    """Рекурсивно переворачивает строку."""
    if len(text) <= 1:
        return text
    return reverse_string(text[1:]) + text[0]

def is_palindrome(text):
    """Рекурсивно проверяет палиндром."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    if len(cleaned) <= 1:
        return True
    if cleaned[0] != cleaned[-1]:
        return False
    return is_palindrome(cleaned[1:-1])

def binary_search(items, target, low=0, high=None):
    """Рекурсивно ищет число в отсортированном списке."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    middle = (low + high) // 2
    if items[middle] == target:
        return middle
    if items[middle] < target:
        return binary_search(items, target, middle + 1, high)
    return binary_search(items, target, low, middle - 1)

print(f"Сумма цифр числа 12345: {sum_digits(12345)}")

word = "Привет"
print(f"Переворот строки «{word}»: {reverse_string(word)}")

phrases = ["А роза упала на лапу Азора", "Программирование"]
for phrase in phrases:
    answer = "да" if is_palindrome(phrase) else "нет"
    print(f"«{phrase}» — палиндром: {answer}")

numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(f"\nОтсортированный список: {numbers}")
for target in [23, 72, 100]:
    index = binary_search(numbers, target)
    if index == -1:
        print(f"Число {target}: не найдено")
    else:
        print(f"Число {target}: индекс {index}")
