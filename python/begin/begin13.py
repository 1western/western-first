r1 = int(input("The radius of the 1st circle: "))
r2 = int(input("The radius of the 2nd circle: "))

pi = 3.14

s1 = pi * (r1 ** 2)
s2 = pi * (r2 ** 2)
s3 = s1 - s2

print(f"The area of 1st circle: {s1}")
print(f"The area of 2nd circle: {s2}")
print(f"The area of 3rd circle (s1-s2): {s3}")