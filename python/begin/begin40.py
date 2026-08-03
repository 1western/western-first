a1 = int(input("Enter the value of coefficient A1: "))
b1 = int(input("Enter the value of coefficient B1: "))
c1 = int(input("Enter the value of coefficient C1: "))

a2 = int(input("Enter the value of coefficient A2: "))
b2 = int(input("Enter the value of coefficient B2: "))
c2 = int(input("Enter the value of coefficient C2: "))


d = a1 * b2 - a2 * b1

x = (c1 * b2 - c2 * b1) / d
y = (a1 * c2 - a2 * c1) / d

print(f"The root X of the equation is: {x}")
print(f"The root Y of the equation is: {y}")



