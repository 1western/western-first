a = int(input("Enter a number A : "))
b = int(input("Enter a number B : "))

print(f"Exactly one of the numbers A and B is odd? - { (a%2!=0) != (b%2!=0)}")
