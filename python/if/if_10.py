a = int(input("Enter a : "))
b = int(input("Enter b : "))


if a!=b:
    total = a+b
    a = total
    b = total
    print(a,b)
else:
    a, b = 0, 0
    print(a, b)

