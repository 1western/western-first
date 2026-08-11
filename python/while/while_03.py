n = int(input("n: "))
k = int(input("k: "))

count = 0
while n >= k:
    n -= k
    count += 1

print("Частное от деления: ", count)
print("Остаток от деления: ",  n)