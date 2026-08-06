x = int(input("Enter x : "))
y = int(input("Enter y : "))
z = int(input("Enter z : "))

# if x > 0 and y > 0 and z > 0 :
#     k = 3
# elif (x > 0 and y > 0 and z < 0) or (x > 0 and y > 0 and z == 0) or (x > 0 and z > 0 and y < 0) or (x > 0 and z > 0 and y == 0) or (z > 0 and y > 0 and x < 0) or (z > 0 and y > 0 and x == 0) :
#     k = 2
# elif (x < 0 and y < 0 and z > 0) or ((x == 0 or x < 0) and (y == 0 or y <0 ) and z > 0) or (x < 0 and z < 0 and y > 0) or ((x == 0 or x < 0) and (z == 0 or z < 0) and y > 0) or (z < 0 and y < 0 and x > 0) or ((z == 0 or z < 0) and (y == 0 or y < 0) and x > 0) :
#     k = 1
# else:
#     k = 0

# print(f"Count of positive numbers:  {k}")

if x > 0 :
    x = 1
else:
    x = 0
if y > 0 :
    y = 1
else:
    y = 0
if z > 0 :
    z = 1
else:
    z = 0

print(f"Count of positive numbers:  {x+y+z}")
