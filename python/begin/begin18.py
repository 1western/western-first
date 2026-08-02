import math

a = int(input("Enter the A point: "))
b = int(input("Enter the b point: "))
c = int(input("Enter the c point: "))

ac = math.fabs(a-c)
bc = math.fabs(b-c)
mul = ac * bc

print(f"The segment AC is {ac}\nThe segment BC is {bc}\nThe multiplication of AC and BC is {sum}")