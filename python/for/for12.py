n = int(input("n: "))

total = 1
for i in range(1,n+1):
    total *= 1+i/10

print(total)