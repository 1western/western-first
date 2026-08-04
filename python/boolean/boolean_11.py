a = int(input("Enter a number A : "))
b = int(input("Enter a number B : "))

print(f"Do numbers A and B have the same parity? - { (a%2!=0) == (b%2!=0)}")