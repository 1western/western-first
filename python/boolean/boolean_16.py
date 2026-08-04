a = int(input("Enter a number A : "))

check_a = (a >= 10) and (a <= 99)
print(f"Number {a} is two-digit number and even : {check_a and a%2==0}")


