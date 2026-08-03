x_kg = int(input("Enter the weight of the chocolate candies: "))
x_price = int(input("Enter the price of the toffee candies: "))

one_x_kg_price = x_price / x_kg
print(f"The price of 1 kg the chocolate candies is: {one_x_kg_price}")

y_kg = int(input("Enter the weight of toffee candies: "))
y_price = int(input("Enter the price of toffee candies: "))

one_y_kg_price = y_price / y_kg
print(f"The price of 1kg toffee candies is: {one_y_kg_price}")


diff = one_x_kg_price / one_y_kg_price

print(f"The difference between chocolate and toffee candies is {diff}")



