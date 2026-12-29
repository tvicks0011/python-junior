price = int(input("Цена: "))
discount = int(input("Скидка: "))
total = price * (1 - discount /  100)
print(f"Итоговая цена: {total:.2f}")