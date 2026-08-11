n = int(input('Enter N: '))

a0 = 1
for i in range(1, n+1):
    a0 = (a0 + 1)/i
    print(f"{a0:.2f}")