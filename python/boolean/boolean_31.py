a = int(input("Enter side of triangle A : "))
b = int(input("Enter side of triangle B : "))
c = int(input("Enter side of triangle C : "))

print(f"Is a triangle with sides a, b, c isosceles? - "
      f"{(a == b) or (a == c) or (b == c) }")