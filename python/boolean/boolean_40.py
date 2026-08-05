x1 = int(input("Enter coordinate x1 : "))
y1 = int(input("Enter coordinate y1 : "))

print(f"Start coordinates are: {x1,y1}")

x2 = int(input("Enter coordinate x2 : "))
y2 = int(input("Enter coordinate y2 : "))

print(f"Finish coordinates are: {x2,y2}")

print(f"Can a knight move from one square to another in one move? - "
      f"{(abs(x1-x2)==1 and abs(y1-y2)==2) or (abs(y1-y2)==1 and abs(x1-x2)==2)}")