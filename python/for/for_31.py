n = int(input('Enter N: '))

a0 = 2
for i in range(1, n+1):
    a0 = 2 + 1 / a0
    print(f"{a0:.2f}")