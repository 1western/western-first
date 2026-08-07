a = int(input("Enter a : "))
b = int(input("Enter b : "))
c = int(input("Enter c : "))


if (a < b and b < c) or (a > b and b > c):
    a *= 2
    b *= 2
    c *= 2
    print(a,b,c)
else:
    a *= -1
    b *= -1
    c *= -1
    print(a, b, c)