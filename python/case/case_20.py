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
    case 3:
        if day >=21:
            print("Овен")
        else:
            print("Рыбы")
    case 4:
        if day >= 20:
            print("Телец")
        else:
            print("Овен")
    case 5:
        if day >=21:
            print("Близнецы")
        else:
            print("Телец")
    case 6:
        if day >= 22:
            print("Рак")
        else:
            print("Близнецы")
    case 7:
        if day >= 23:
            print("Лев")
        else:
            print("Рак")
    case 8:
        if day >= 23:
            print("Дева")
        else:
            print("Лев")
    case 9:
        if day >= 23:
            print("Весы")
        else:
            print("Дева")
    case 10:
        if day >= 23:
            print("Скорпион")
        else:
            print("Весы")
    case 11:
        if day >= 23:
            print("Стрелец")
        else:
            print("Скорпион")
    case 12:
        if day >= 22:
            print("Козерог")
        else:
            print("Стрелец")