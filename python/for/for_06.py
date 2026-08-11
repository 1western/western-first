price_one = float(input("enter price of one kg: "))


for i in range(12,21,2):
    print(f"price of {i/10} is {price_one * (i/10)}")