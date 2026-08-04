a = int(input("Enter a number A : "))
b = int(input("Enter a number B : "))
c = int(input("Enter a number C : "))

d = b ** 2 - 4 * a * c
print(f"Does the quadratic equation Ax^2 + Bx + C = 0 have real roots? - {d >= 0}")