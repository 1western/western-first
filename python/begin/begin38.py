print("solve linear equation Ax+B = 0")

a = int(input("Enter the value of coefficient A: "))
b = int(input("Enter the value of coefficient B: "))

x = - b / a
print(f"The value of x is {x}")

result = a * x + b
print(f"The result is {result}")
