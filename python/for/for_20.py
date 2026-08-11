n = int(input("n: "))

factorial = 1
total = 0
for i in range(1,n+1):
    factorial *= i
    print(factorial)
    total += factorial

print(f"last factorial = {factorial}")
print(f"total = {total}")