import math

print(f"Find the roots of a quadratic equation Ax^2 + Bx + C = 0 ")

a = int(input("Enter the value of coefficient A: "))
b = int(input("Enter the value of coefficient B: "))
c = int(input("Enter the value of coefficient C: "))

d = b**2 - 4*a*c
x1 = (-b + math.sqrt(d)) / (2*a)
x2 = (-b - math.sqrt(d)) / (2*a)

print(f"The root x1 of the equation is {x1}.")
print(f"The root x2 of the equation is {x2}.")

print(f"The smallest root {min(x1,x2)}.")
print(f"The largest root {max(x1,x2)}.")