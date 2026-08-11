x = float(input("x: "))
n = int(input("n: "))

total = x
chisl = 1
znam =1

for i in range(1, n+1):
    chisl *= (2 * i - 1)
    znam *= (2*i)
    print(i, znam)
    total += chisl * x**(2*i+1) / (znam * (2*i+1))

