import math

print("Enter 1st point: (x1,y1) ")
x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
print("Enter 2nd point: (x2,y2) ")
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))
print("Enter 3rd point: (x3,y3) ")
x3 = int(input("Enter x3: "))
y3 = int(input("Enter y3: "))

a = math.sqrt((x2-x1)**2+(y2-y1)**2)
b = math.sqrt((x3-x1)**2+(y3-y1)**2)
c = math.sqrt((x2-x3)**2+(y2-y3)**2)

print(f"The distance A between x1y1 and x2y2 is: {a}")
print(f"The distance B between x1y1 and x3y3 is: {b}")
print(f"The distance C between x2y2 and x3y3 is: {c}")

perimeter = a+b+c
print(f"The perimeter of triangle is: {perimeter}")

p = perimeter/2
s = math.sqrt(p*(p-a)*(p-b)*(p-c))
print(f"The area of triangle is: {s}")
