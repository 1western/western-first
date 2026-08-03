number = int(input("Enter a number >= 100 and <= 999: "))

a = number // 100
b = number // 10 % 10
c = number % 10

acb = a * 100 + c * 10 + b
print(f"a number obtained by rearranging the tens and units digits of the original number: {acb}")