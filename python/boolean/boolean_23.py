number = int(input("Enter a number  (>=1000) : "))

a = number // 1000
b = number // 100 % 10
c = number // 10 % 10
d = number % 10

ab = a * 10 + b
cd = d * 10 + c

print(f"Does this number read the same from left to right and from right to left? - {ab == cd}")