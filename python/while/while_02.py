a = int(input("a: "))
b = int(input("b: "))

count = 0

while a >= b:
    a -=b
    count += 1

print(a)
print(count)