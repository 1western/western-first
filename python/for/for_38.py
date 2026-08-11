n = int(input("Enter N: "))


rez = 0
for i in range(1,n+1):
    power = 1
    for j in range(n-i+1):
        power *= i
        print(f"{i} ^ {j} = {power}")
    rez += power

print(rez)