import math
v1 = int(input("Enter the speed of 1st car: "))
v2 = int(input("Enter the speed of 2nd car: "))

s = float(input("Enter the distance between: "))
t1 = float(input("Enter the time T between cars: "))

s_sum = math.fabs(s - t1 * (v1+v2))

print(f"The total distance between cars after T-hours is: {s_sum}")