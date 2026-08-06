a = int(input("Enter a : "))
b = int(input("Enter b : "))
c = int(input("Enter c : "))

if a <= b and a <= c:
    print(f"the smallest number is a: {a}")
    if b >= c:
        print(f"the largest number is b: {b}")
    else:
        print(f"the largest number is c: {c}")
elif b <= a and b <= c:
    print(f"the smallest number is b: {b}")
    if a >= c:
        print(f"the largest number is a: {a}")
    else:
        print(f"the largest number is c: {c}")
else:
    print(f"the smallest number is c: {c}")
    if a >= b:
        print(f"the largest number is a: {a}")
    else:
        print(f"the largest number is b: {b}")