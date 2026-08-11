x = float(input("x: "))
n = int(input("n: "))

total = x

for i in range(1, n+1):
    total += (-1)**i * x**(2*i+1) / (2*i+1)

print(total)