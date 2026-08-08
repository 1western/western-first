day = int(input("Enter the day: "))
month = int(input("Enter the month: "))



match month:
    case 1 | 3 | 5 | 7 | 8 | 10 | 12  :
        if day == 31:
            day = 0
    case 4 | 6 | 9 | 11 :
        if day == 30:
            day = 0
    case 2:
        if day == 28:
            day = 0
    case _: print("error")

if day == 0:

    if month == 12:
        month = 1
    else:
        month +=1

day += 1

print(f"next day {day} and month {month} ")