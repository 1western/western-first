n = int(input("n: "))
a = float(input("a: "))

total = 0
for i in range(0,n+1):
    print((-1)**i * a**i)
    total += (-1)**i * a**i

print(f"total = {total}")