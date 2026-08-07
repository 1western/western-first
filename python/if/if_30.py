x = int(input("Enter x : "))

if x <= 9 :
    if x % 2 == 0:
        print("x is even number")
    else:
        print("x is odd number")
elif x<=99 :
    if x % 2 == 0:
        print("x is even two-digit number")
    else:
        print("x is odd two-digit number")
else:
    if x % 2 == 0:
        print("x is even three-digit number")
    else:
        print("x is odd three-digit number")