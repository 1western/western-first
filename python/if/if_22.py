x = int(input("Enter x : "))
y = int(input("Enter y : "))


if x < 0 and y > 0:
    total = 2
elif x < 0 and y < 0:
    total = 3
elif x > 0 and y < 0:
    total = 4
else:
    total = 1

print(total)