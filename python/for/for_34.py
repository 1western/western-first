n = int(input('Enter N: '))

a1 = 1
a2 = 2
print(f"a1 ={a1} a2 ={a2}")

for i in range(3,n+1):
    a0 = ( a1 + 2 * a2 ) / 3
    a1 = a2
    a2 = a0
    print(f"a({i}) = {a0}")
