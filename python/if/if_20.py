a = int(input("Enter a : "))
b = int(input("Enter b : "))
c = int(input("Enter c : "))

if abs(a-b) > abs(a-c):
    distance = abs(a - c)
    print(f"point c - {c} , distance = {distance}")
elif abs(a-b) == abs(a-c):
    print(f"the same distance ")
else:
    distance = abs(a - b)
    print(f"point b - {b} , distance = {distance}")