x_kg = int(input("Enter the weight of the candies: "))
price = int(input("Enter the price of the candies: "))

one_kg_price = price / x_kg
print(f"The price of 1 kg the candies is: {one_kg_price}")

y_kg = int(input("Enter the weight of the candies: "))

price_y_kg = one_kg_price * y_kg
print(f"The price of {y_kg} kg the candies is: {price_y_kg}")
