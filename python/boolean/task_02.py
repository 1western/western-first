x1 = int(input("Enter coordinate x1 : "))
y1 = int(input("Enter coordinate y1 : "))

print(f"Start coordinates are: {x1,y1}")

x2 = int(input("Enter coordinate x2 : "))
y2 = int(input("Enter coordinate y2 : "))

print(f"Second coordinates are: {x2,y2}")

x3 = int(input("Enter coordinate x3 : "))
y3 = int(input("Enter coordinate y3 : "))

print(f"Third coordinates are: {x3,y3}")

print(f"Are all three fields the same color? - "
      f"{((x1 + y1) % 2 != 0) == ((x2 + y2) % 2 != 0) == ((x3 + y3) % 2 != 0)}")
