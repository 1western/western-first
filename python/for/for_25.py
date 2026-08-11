x = float(input("x: "))
n = int(input("n: "))

total = 0
for i in range(1, n + 1):
    total += (-1)**(i-1) * x**i / i

print(total)