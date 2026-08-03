number = int(input("Enter a number >= 100 and <= 999: "))


c = number % 10
print(f"The third digit of the given number {c}")

b = number // 10 % 10
print(f"The second digit of the given number {b}")
