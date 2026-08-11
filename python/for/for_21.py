n = int(input("n: "))

factorial = 1
total = 0
for i in range(1,n+1):
    factorial *= i
    total += 1 / factorial

print(f"total = {total}")