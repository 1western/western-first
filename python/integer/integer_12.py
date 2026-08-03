number = int(input("Enter a number >= 100 and <= 999: "))

a = number // 100
b = number // 10 % 10
c = number % 10

cba = c * 100 + b * 10 + a

print(f"Inverted number is {cba}")