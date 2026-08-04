number = int(input("Enter a number  (>=100) : "))

a = number // 100
b = number // 10 % 10
c = number % 10

print(f"Number {number} is {a} and {b} and {c}")
print(f"Do the digits of a given number form an ascending or descending sequence? - "
      f"{((a<b) and (b<c) and (a<c)) or ((a>b) and (b>c) and (a>c))}")