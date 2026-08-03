number = int(input("Enter a number >= 100 and <= 999: "))

a = number // 100
b = number // 10 % 10
c = number % 10

cab = c * 100 + a * 10 + b
print(f"Crossed out the first number from the left and added it to the right: {cab}")