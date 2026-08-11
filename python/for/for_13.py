n = int(input("n: "))

total = 0
sign = 1
for i in range(1,n+1):
    res = (1 + i/10) * sign
    sign *= -1
    print(res)

print(res)