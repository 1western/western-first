number = int(input("Enter a number >= 100 and <= 999: "))

a = number // 100
b = number // 10 % 10
c = number % 10

bac = b * 100 + a * 10 + c
print(f"A number obtained by rearranging the hundreds and tens digits of the original number: {bac}")