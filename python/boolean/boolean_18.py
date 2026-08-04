a = int(input("Enter a number A : "))
b = int(input("Enter a number B : "))
c = int(input("Enter a number C : "))


print(f"Among the three given integers, is there at least one matching pair? - "
      f"{(a + b == 0) or (a + c == 0) or (b + c == 0)}")