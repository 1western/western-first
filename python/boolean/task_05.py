x1 = int(input("Enter coordinate x1 : "))
y1 = int(input("Enter coordinate y1 : "))

print(f"Start coordinates are: {x1,y1}")

dx = (((x1 >= 1 and x1 <= 8) and y1 == 1) or ((x1 >= 1 and x1 <= 8) and y1 == 8))
dy = (((y1 >= 1 and y1 <= 8) and x1 == 1) or ((y1 >= 1 and y1 <= 8) and x1 == 8))


print(f"Is this field (x1, y1) on the edge of the board (that is, on the border, not inside)?-\n"
      f"{dx or dy}")