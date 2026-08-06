x1 = int(input("Enter coordinate x1 : "))
y1 = int(input("Enter coordinate y1 : "))

print(f"Start coordinates are: {x1,y1}")

x2 = int(input("Enter coordinate x2 : "))
y2 = int(input("Enter coordinate y2 : "))

print(f"Finish coordinates are: {x2,y2}")

print(f"These two cells are on the same diagonal of the board, running from northwest to southeast? - "
      f"{(x1 - x2 == y1 - y2) and (x1 != x2)}")