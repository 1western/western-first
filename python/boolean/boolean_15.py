a = int(input("Enter a number A : "))
b = int(input("Enter a number B : "))
c = int(input("Enter a number C : "))

print(f"Exactly two of the numbers A, B, C is positive? - {(a > 0 and b > 0 and c < 0) or (b > 0 and c > 0 and a < 0) or (a > 0 and c > 0 and b < 0)}")