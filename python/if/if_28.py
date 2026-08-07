year = int(input("Enter year : "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    days = 366
else:
    days = 365

print(f"The year has {days} days")