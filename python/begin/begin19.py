import math

print("Enter 1st point: (x1,y1) ")
x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
print("Enter 2nd point: (x2,y2) ")
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

side_x = math.fabs(x2-x1)
side_y = math.fabs(y2-y1)

perimeter = 2 * (side_x + side_y)
area = (side_x * side_y)

print(f"Perimeter: {perimeter}, Area: {area}")

