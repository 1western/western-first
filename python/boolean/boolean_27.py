x = int(input("Enter coordinate x : "))
y = int(input("Enter coordinate y : "))

print(f"The point with coordinates (x, y) lies in the second or third coordinate quadrant? - "
      f"{(x <= 0 and y >= 0) or (x <= 0 and y <= 0)}")