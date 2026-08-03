a = int(input("Enter a number A: "))
b = int(input("Enter a number B: "))
c = int(input("Enter a number C: "))

ac = a // c
bc = b // c
count_squares = ac * bc
print(f"The number of squares placed on a rectangle AB: {count_squares}")

square_area = count_squares * c**2
print(f"The area occupied by squares: {square_area}")
free_rectangle_area = a*b - square_area
print(f"The free area of the rectangle: {free_rectangle_area}")