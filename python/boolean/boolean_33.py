a = int(input("Enter side of triangle A : "))
b = int(input("Enter side of triangle B : "))
c = int(input("Enter side of triangle C : "))

print(f"Is a triangle with sides a, b, c a right triangle? - "
      f"{ (a**2+b**2 == c**2) or (a**2 + c**2 == b**2) or (b**2 +c**2 == a**2) }")