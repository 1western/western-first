k_day = int(input("Enter day (1-365): "))
print("0 - Sunday, 1 - Monday, 2 - Tuesday, 3 - Wednesday, 4 - Thursday, 5 - Friday, 6 - Saturday")
first_january = int(input("Enter first january (0-6): "))
day_of_week = (first_january + (k_day - 1)) % 7
print(f"Day of the week number: {day_of_week}")