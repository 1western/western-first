year = int(input("Enter a year: "))

animal = year % 12
animal_color = year % 10

match animal_color:
    case 0 | 1:
        print("Год Бел ")
    case 2 | 3:
        print("Год Син ")
    case 4 | 5:
        print("Год Зелен")
    case 6 | 7:
        print("Год Красн")
    case 8 | 9:
        print("Год Желт")

match animal:
    case 0 | 1 | 4 | 5 | 9 | 10 | 11:
        print("ой")
    case 2 | 3:
        print("ей")
    case 6 | 7 | 8:
        print("ого")

match animal:
    case 0:
        print("Обезьяны")
    case 1:
        print("Петуха")
    case 2:
        print("Собаки")
    case 3:
        print("Свиньи")
    case 4:
        print("Крысы")
    case 5:
        print("Быка")
    case 6:
        print("Тигра")
    case 7:
        print("Кролика")
    case 8:
        print("Дракона")
    case 9:
        print("Змеи")
    case 10:
        print("Лошади")
    case 11:
        print("Козы (Овцы)")
