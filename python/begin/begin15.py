import math
s = int(input("The area of the circle: "))

pi = 3.14

r = math.sqrt(s / pi)
d = 2 * r
l = 2 * pi * r
print(f"The diameter of the circle is {d} and the length of the circle is {l}")