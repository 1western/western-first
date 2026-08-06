a = int(input("Enter a : "))
b = int(input("Enter b : "))
c = int(input("Enter c : "))

if (b <= a and a <= c) or (a <= b and a >= c):
    print(f"a - {a}")
elif (a <= b and b <=c) or (a >= b and b >= c):
    print(f"b - {b}")
else:
    print(f"c - {c}")

