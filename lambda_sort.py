words = ["Python", "кот", "Алгоритм", "яблоко", "БАНАН", "дом", "Ёж", "строка"]

print("Исходный список:")
print(words)
print("\nПосле сортировки по длине и алфавиту:")
print(sorted(words, key=lambda s: (len(s), s.lower())))

same_length = ["abc", "ABC", "a", "ab", "Б", "б", "аб"]
print("\nПроверка при одинаковой длине:")
print(sorted(same_length, key=lambda s: (len(s), s.lower())))
