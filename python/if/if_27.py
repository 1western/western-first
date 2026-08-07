x = float(input("Enter x : "))

if x < 0:
    fx = 0
    print(f"f(x) = {fx}")
elif int(x) % 2 == 0:
    fx = 1
    print(f"f(x) = {fx}")
elif int(x) % 2 != 0:
    fx = -1
    print(f"f(x) = {fx}")