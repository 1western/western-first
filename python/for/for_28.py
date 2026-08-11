x = float(input("x: "))
n = int(input("n: "))

total = 1
chisl = 1
znam =1
power = 1

for i in range(1, n+1):
    chisl *= (2 * i - 3)
    znam *= 2*i
    power *= x*(-1)
    total +=  chisl * power / (znam)

print(total)


