import math
#begin 10
a = int(input("Enter the number A: "))
b = int(input("Enter the number B: "))
a_pow = math.pow(a,2)
b_pow = math.pow(b,2)
print(f" The square of a number A is: {a_pow}")
print(f" The square of a number B is: {b_pow}")

print(f" The sum of square numbers A and B is: {a_pow + b_pow}")
print(f" The diff of square numbers A and B is: {a_pow - b_pow}")
print(f" The multiplication of square numbers A and B is: {a_pow * b_pow}")
print(f" The division of square numbers A and B is: {a_pow / b_pow}")