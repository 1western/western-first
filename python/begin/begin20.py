import math

print("Enter 1st point: (x1,y1) ")
x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
print("Enter 2nd point: (x2,y2) ")
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

distance = math.sqrt((x2-x1)**2+(y2-y1)**2)
print(f"The distance between 1st and 2nd points is {distance}")