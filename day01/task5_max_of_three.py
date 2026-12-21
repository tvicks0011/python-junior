pay1 = int(input("Первое число:"))
pay2 = int(input("Второе число:"))
pay3 = int(input("Третье число:"))
if pay1 >= pay2 and pay1 >= pay3:
    largest = pay1 
elif pay2 >= pay1 and pay2 >= pay3:
    largest = pay2 
else: 
    largest = pay3 
print(f"Большее число: {largest}")
