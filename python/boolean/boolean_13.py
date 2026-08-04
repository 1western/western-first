a = int(input("Enter a number A : "))
b = int(input("Enter a number B : "))
c = int(input("Enter a number C : "))

print(f"Exactly one of the numbers A, B, C is positive? - {(a>0) or (b>0) or (c>0)}")