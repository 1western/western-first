x = int(input("Enter x : "))
y = int(input("Enter y : "))
z = int(input("Enter z : "))

x1,y1,z1 = 0,0,0
if x > 0 :
    x = 1
else:
    x1 = 1
if y > 0 :
    y = 1
else:
    y1 = 1
if z > 0 :
    z = 1
else:
    z1 = 1

print(f"Count of positive numbers:  {x+y+z}")
print(f"Count of negative numbers:  {x1+y1+z1}")