day = int(input("Enter the day: "))
month = int(input("Enter the month: "))

day -= 1
if day == 0:
    month -= 1
    if month == 0:
        month = 12

match month:
    case 1: day = 31
    case 2: day = 28
    case 3: day = 31
    case 4: day = 30
    case 5: day = 31
    case 6: day = 30
    case 7: day = 31
    case 8: day = 31
    case 9: day = 30
    case 10: day = 31
    case 11: day = 30
    case 12: day = 31
    case _: print("error")

print(f"previous month {month} and day {day} ")