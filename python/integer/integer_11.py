number = int(input("Enter a number >= 100 and <= 999: "))

a = number // 100
b = number // 10 % 10
c = number % 10

print(f"The sum of these digits: {a + b + c}")
print(f"The product of these digits: {a * b * c} ")

