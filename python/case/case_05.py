operation = int(input("Enter the operation you want to perform\n"
                      "1 - addition, 2 - subtraction, 3 - multiplication, 4 - division : "))

a = int(input("Enter the first number A : "))
b = int(input("Enter the second number B : "))

match operation:
    case 1:
        print(f"{a} + {b} = {a+b}")
    case 2:
        print(f"{a} - {b} = {a-b}")
    case 3:
        print(f"{a} * {b} = {a*b}")
    case 4:
        print(f"{a} / {b} = {a/b}")
    case _:
        print(f"error")