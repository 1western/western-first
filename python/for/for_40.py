a = int(input("a: "))
b = int(input("b: "))

for i in range(a,b + 1):
    for j in range(i - a + 1 ):
        print(i,end=" ")
    print()