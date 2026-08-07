x = int(input("Enter x : "))

if x <= 0:
    fx = -1 * x
    print(f"f(x) = -x = {fx}")
elif x > 0 and x < 2:
    fx = x ** 2
    print(f"f(x) = x^2 = {fx}")
elif x >= 2:
    fx = 4
    print(f"f(x) = {fx}")

