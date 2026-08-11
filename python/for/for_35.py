n = int(input('Enter N: '))

a1 = 1
a2 = 2
a3 = 3
print(f"a(1) = {a1}")
print(f"a(2) = {a2}")
print(f"a(3) = {a3}")
for i in range(4,n+1):
    a0 = a3 + a2 - 2*a1
    a1 = a2
    a2 = a3
    a3 = a0
    print(f"a({i}) = {a0}")