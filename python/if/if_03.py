x = int(input("Enter x : "))

print(f"number x is {x}")

if x > 0:
    print(f"number x is positive and x + 1 is {x + 1}")
elif x == 0:
    x = 10
    print(f"number x is zero and  x is { x }")
else:
    print(f'number x is not positive and x - 2 is {x - 2}')
