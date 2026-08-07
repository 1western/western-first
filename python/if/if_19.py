a = int(input("Enter a : "))
b = int(input("Enter b : "))
c = int(input("Enter c : "))
d = int(input("Enter d : "))

if a == b and b == c:
    number = 4
elif a == b and b == d:
    number = 3
elif a == c and a == d:
    number = 2
else:
    number = 1

print(number)