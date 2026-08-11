a = int(input("a: "))
b = int(input("b: "))

total = 0

for i in range(a,b+1):
    total += i**2

print(total)