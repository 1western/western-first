x = float(input("x: "))
n = int(input("n: "))

factorial = 1
total = 1
for i in range(1, n + 1):
    factorial *= i
    print(f"factorial {i} = {factorial}")
    total += x**i / factorial

# print(f"total = {total}")