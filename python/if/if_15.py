a = int(input("Enter a : "))
b = int(input("Enter b : "))
c = int(input("Enter c : "))

if a <= b and a <= c:
    print(f"the smallest number is a: {a}")
    temp = b + c
    print(f"sum of b and c is: {temp}")
elif b <= a and b <= c:
    print(f"the smallest number is b: {b}")
    temp = a + c
    print(f"sum of a and c is: {temp}")
else:
    print(f"the smallest number is c: {c}")
    temp = a + b
    print(f"sum of a and b is: {temp}")