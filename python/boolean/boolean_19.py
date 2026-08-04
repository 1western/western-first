number = int(input("Enter a number  (>=100) : "))

a = number // 100
b = number // 10 % 10
c = number % 10

print(f"Number {number} is {a} and {b} and {c}")
print(f"Are all digits of a given number different? - "
      f"{(a!=b) and (b!=c) and (c!=a)}")