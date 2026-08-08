units_weight = int(input("Enter units of weight\n"
                          "1 — kilogram, 2 — milligram, 3 — gram, 4 — ton, 5 — centner: "))

current_weight = int(input("Enter weight: "))

match units_weight:
    case 1:
        print(f"{current_weight} kilogram in kilogram is: {current_weight } ")
    case 2:
        print(f"{current_weight} milligram in kilogram is: {current_weight * 1000000} ")
    case 3:
        print(f"{current_weight} gram in kilogram is: {current_weight / 1000} ")
    case 4:
        print(f"{current_weight} ton in kilogram is: {current_weight * 1000} ")
    case 5:
        print(f"{current_weight} centner in kilogram is: {current_weight * 100} ")
    case _:
        print(f"error ")