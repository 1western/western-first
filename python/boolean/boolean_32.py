a = int(input("Enter side of triangle A : "))
b = int(input("Enter side of triangle B : "))
c = int(input("Enter side of triangle C : "))

print(f"Is there a triangle with sides a, b, c? - "
      f"{ (a + b > c) or (a + c > b) or ( b + c > a) }")