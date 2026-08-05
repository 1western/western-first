x = int(input("Enter coordinate x : "))
y = int(input("Enter coordinate y : "))

print(f'point (x,y) - {x,y}')

x1 = int(input("Enter coordinate x1 : "))
y1 = int(input("Enter coordinate y1 : "))

print(f'point (x1,y1) - {x1,y1}')

x2 = int(input("Enter coordinate x2 : "))
y2 = int(input("Enter coordinate y2 : "))

print(f'point (x1,y1) - {x2,y2}')

print(f"Does the point with coordinates (x, y) lie inside the rectangle? - "
      f"{(x >= x1 and x <= x2) and ( y <= y1 and y >= y2) }")