a = int(input("Enter a : "))
b = int(input("Enter b : "))
c = int(input("Enter c : "))

if a == b and (a > c or a < c ):
    k=3
    print(k)
elif b == c and (c > a or c < a):
    k=1
    print(k)
else:
    k=2
    print(k)