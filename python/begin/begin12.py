import math

a = int(input("Enter the leg of the right triangle A: "))
b = int(input("Enter the leg of the right triangle B: "))
c = math.sqrt(a**2 + b**2)

print(f" The hypotenuse of the triangle is: {c}")
print(f" The perimeter of the triangle is: {a + b + c}")
print(f" The square of the triangle is: {(a * b) / 2 }")