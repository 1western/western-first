x = int(input("Enter x : "))

if x < -2 or x > 2:
    fx = 2 * x
    print(f"f(x) = 2 * x = {fx}")
else:
    fx = -3 * x
    print(f"f(x) = -3 * x = {fx}")