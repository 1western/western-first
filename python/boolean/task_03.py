x1 = int(input("Enter coordinate x1 : "))
y1 = int(input("Enter coordinate y1 : "))

print(f"Start coordinates are: {x1,y1}")

x2 = int(input("Enter coordinate x2 : "))
y2 = int(input("Enter coordinate y2 : "))

print(f"Second coordinates are: {x2,y2}")


print(f"Can a pawn standing on the square (x1, y1) and moving in the direction of increasing y-coordinate capture a piece standing on the square (x2, y2) in one move? -\n"
      f"{abs(x1-x2)==1 and (y1-y2)==-1}")

