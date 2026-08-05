x1 = int(input("Enter coordinate x1 : "))
y1 = int(input("Enter coordinate y1 : "))

print(f"First coordinates are: {x1,y1}")

x2 = int(input("Enter coordinate x2 : "))
y2 = int(input("Enter coordinate y2 : "))

print(f"Second coordinates are: {x2,y2}")

first_color = (x1 + y1) % 2 != 0
second_color = (x2 + y2) % 2 != 0

print(f"These fields have the same color? - "
      f"{first_color == second_color}")