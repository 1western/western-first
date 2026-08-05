import math

x1 = int(input("Enter coordinate x1 : "))
y1 = int(input("Enter coordinate y1 : "))

print(f"Start coordinates are: {x1,y1}")

x2 = int(input("Enter coordinate x2 : "))
y2 = int(input("Enter coordinate y2 : "))

print(f"Finish coordinates are: {x2,y2}")

print(f"Can the king move from one square to another in one move? - "
      f"{(math.fabs(x1-x2) <= 1) and (math.fabs(y1-y2) <= 1)}")

