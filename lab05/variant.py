text = input("Введите строку: ")
words = text.split()
count = 0 

for word in words:
    clean = word.strip(".,!?;:").lower()
    if clean == "":
        continue
    if "а" not in clean:
        print(clean)
        count += 1
        
print()
if count == 0:
    print("Нет совпадений")

print(f"Количество: {count}")
