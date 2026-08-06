a = int(input("Enter a : "))
b = int(input("Enter b : "))

if a > b:
    print("a > b then b will be a and a will be b")
    a , b = b , a
    print("a now b are b and a")
    print(a,b)
else:
    print("the numbers are equal")

