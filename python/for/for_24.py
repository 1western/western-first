x = float(input("x: "))
n = int(input("n: "))

factorial = 1
total = 1

for i in range(1, n + 1):
    factorial *= (2*i) * (2*i-1)
    print(f"factorial {2*i} = {factorial}")
    total += (-1)**i * x**(2*i) / factorial

print(f"total = {total}")
