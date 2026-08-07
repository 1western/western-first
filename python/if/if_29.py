x = int(input("Enter x : "))

if x > 0:
    if x % 2 == 0:
        print("even positive")
    else:
        print("odd positive")
elif x < 0:
    if x % 2 == 0:
        print("even negative")
    else:
        print("odd negative")
else:
    print("zero")