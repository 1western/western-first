units_length = int(input("Enter units of length\n"
                          "1 — decimeter, 2 — kilometer, 3 — meter, 4 — millimeter, 5 — centimeter: "))

current_length = int(input("Enter length of a segment: "))

match units_length:
    case 1:
        print(f"{current_length} decimeters in meter is: {current_length / 10} ")
    case 2:
        print(f"{current_length} kilometers in meter is: {current_length * 1000} ")
    case 3:
        print(f"{current_length} meter in meter is: {current_length} ")
    case 4:
        print(f"{current_length} millimeter in meter is: {current_length / 1000} ")
    case 5:
        print(f"{current_length} centimeter in meter is: {current_length / 100} ")
    case _:
        print(f"error ")