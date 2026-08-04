a = int(input("Enter a number A : "))

check_a = (a >= 100) and (a <= 999)
print(f"Number {a} is three-digit number and odd : {check_a and a%2!=0}")