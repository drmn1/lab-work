text = input("Введите текст: ")
old_len = len(text)


normalized = " ".join(text.split())


new_len = len(normalized)


words = normalized.split()
word_count = len(words)

print(f"Исходная длина: {old_len}")
print(f"Новая длина: {new_len}")
print(f"Нормализованный текст: {normalized}")
print(f"Количество слов: {word_count}")
