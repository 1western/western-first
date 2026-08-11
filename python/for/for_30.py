import math
a = float(input("Точка a: "))
b = float(input("Точка b: "))
n = int(input("Кол-во отрезков n: "))

distance_ab = b - a
distance_h = distance_ab / n
print(f"Длина каждого отрезка : {distance_h:.2f}")

print(f"f(x) = 1 - sin(x) ")
for i in range(0, n+1):
    print(f"f({i}) = {1 - math.sin(a+distance_h*i):.2f}")
