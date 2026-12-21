
leapyear = int(input("Назови любой год:"))

if (leapyear % 4 == 0 and leapyear % 100 != 0) or leapyear % 400 == 0:
    print("Високостный год")
else:
    print("Не високостный")
