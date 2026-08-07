import math

x = int(input("Enter x : "))

if x > 0:
    fx = 2 * math.sin(x)
    print(f"f(x) = 2 * sin(x) = {fx}")
elif x <= 0:
    fx = 6 - x
    print(f"f(x) = 6 - x = {fx}")

