#begin 6
a = int(input("Enter the length of the edge A rectangular parallelepiped: "))
b = int(input("Enter the length of the edge B rectangular parallelepiped: "))
c = int(input("Enter the length of the edge C rectangular parallelepiped: "))

print(f"The volume of the rectangular parallelepiped is: {a*b*c}")
print(f"The surface area of the rectangular parallelepiped is: {2 * (a * b + b * c + a * c)}")