x = int(input("Enter coordinate x : "))
y = int(input("Enter coordinate y : "))

print(f"Is this field white? - "
      f"{(x + y)%2 != 0}")