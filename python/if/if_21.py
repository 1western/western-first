x = int(input("Enter x : "))
y = int(input("Enter y : "))


if x == 0 and y == 0:
    total = 0
elif y == 0:
    total = 1
elif x == 0:
    total = 2
else:
    total = 3

print(total)