k_day = int(input("Enter day (1-365): "))
print("0 - Sunday, 1 - Monday, 2 - Tuesday, 3 - Wednesday, 4 - Thursday, 5 - Friday, 6 - Saturday")
day_of_week = (1 + (k_day - 1)) % 7
print(f"Day of the week number: {day_of_week}")