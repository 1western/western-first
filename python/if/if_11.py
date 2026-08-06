a = int(input("Enter a : "))
b = int(input("Enter b : "))

if a!=b:
    if a > b:
        temp = a
    else:
        temp = b
    a = temp
    b = temp
    print(a,b)
else:
    a, b = 0, 0
    print(a, b)
