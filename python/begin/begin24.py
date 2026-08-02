a = int(input("Enter the num A: "))
b = int(input("Enter the num B: "))
c = int(input("Enter the num c: "))

print(f"Stock Num A: {a}, Num B: {b}, Num C: {c}")
print("changing positions")

a1 = a
a = b
b = c
c = a1

print(f"Num A: {a}, Num B: {b}, Num C: {c}")