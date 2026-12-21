b = input("Какая цена ? ")
c = int(input("Цена: "))
x = input("Какая скидка ? ")
a = int(input("Скидка: "))
v = (c * a / 100)
m = c - v 
print(f"Цена со скидкой: {m}")