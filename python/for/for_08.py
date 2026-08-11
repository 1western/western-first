a = int(input("a: "))
b = int(input("b: "))

total = 1

for i in range(a,b+1):
    total *= i

print(total)