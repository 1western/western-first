n = int(input("enter N: "))
k = int(input("enter K: "))

print("n^K")
rez = 0
for i in range(1,n+1):
    power = 1
    for j in range(1,k+1):
        power *= i
        print(power , end=" ")
    print()
    rez += power

print(f"rez = {rez}")