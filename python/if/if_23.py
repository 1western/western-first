x1 = int(input("Enter x1 : "))
y1 = int(input("Enter y1 : "))
print(f"point A: {x1,y1}")

x2 = int(input("Enter x2 : "))
y2 = int(input("Enter y2 : "))
print(f"point B: {x2,y2}")

x3 = int(input("Enter x3 : "))
y3 = int(input("Enter y3 : "))
print(f"point C: {x3,y3}")

x4 , y4 = 0 , 0

if x2 == x3:
    x4 = x1
if x1 == x3:
    x4 = x2
if x1 == x2:
    x4 = x3

if y1 == y2:
    y4 = y3
if y1 == y3:
    y4 = y2
if y2 == y3:
    y4 = y1

print(f"point D: {x4,y4}")
