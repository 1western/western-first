a = int(input("Enter a number A : "))
b = int(input("Enter a number B : "))
c = int(input("Enter a number C : "))


print(f"Is number B between numbers A and C?: {a < b < c or c < b < a }")