day = int(input("Enter day: "))
month = int(input("Enter month: "))

match month:
    case 1:
        if day >=20:
            print("Водолей")
        else:
            print("Козерог")
    case 2:
        if day >=19:
            print("Рыбы")
        else:
            print("Водолей")
