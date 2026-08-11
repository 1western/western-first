n = int(input("n: "))
a = float(input("a: "))

total = 0
for i in range(0,n+1):

    total += a ** i

print(total)