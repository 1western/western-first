x1 = int(input("Enter coordinate x1 : "))
y1 = int(input("Enter coordinate y1 : "))

print(f"Start coordinates are: {x1,y1}")

x2 = int(input("Enter coordinate x2 : "))
y2 = int(input("Enter coordinate y2 : "))

print(f"Second coordinates are: {x2,y2}")

dy = ((x1 == 1 and x2 == 1) or (x1 == 8 and x2 == 8)) and (y1 == 1 or y1 == 8) and (y2==1 or y2 == 8)
dx = ((y1 == 1 and y2 == 1) or (y1 == 8 and y2 == 8)) and (x1 == 1 or x1 == 8) and (x2==1 or x2 == 8)

print(f"Are the square (x1,y1) and the square (x2,y2) corner squares of the board located on the same side of the board?-\n"
      f"{dx or dy}")