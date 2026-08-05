x1 = int(input("Enter coordinate x1 : "))
y1 = int(input("Enter coordinate y1 : "))

print(f"Start coordinates are: {x1,y1}")

x2 = int(input("Enter coordinate x2 : "))
y2 = int(input("Enter coordinate y2 : "))

print(f"Finish coordinates are: {x2,y2}")

print(f"Can a queen move from one square to another in one move? - "
      f"{((x1 == x2) or (y1 ==y2)) or (abs(x1-x2) == abs(y1-y2))}")