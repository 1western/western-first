count = int(input("Enter count (10-40): "))

match count:
    case 11:
        print(f"одинадцать учебных заданий.")
    case 12:
        print("двенадцать учебных заданий.")
    case 13:
        print("тринадцать учебных заданий.")
    case 14:
        print("четырнадцать учебных заданий.")
    case 15:
        print("пятнадцать учебных заданий.")
    case 16:
        print("шестнадцать учебных заданий.")
    case 17:
        print("семнадцать учебных заданий.")
    case 18:
        print("восемнадцать учебных заданий.")
    case 19:
        print("девятнадцать учебных заданий.")

if count == 10 and count >= 20 and count <= 40:
    a1 = count // 10
    a2 = count % 10
    print(a1,a2)

    match a1:
        case 1:
            print(f"десять")
        case 2:
            print("двадцать")
        case 3:
            print("тридцать")
        case 4:
            print("cорок")

    match a2:
        case 0:
            print("")
        case 1:
            print("одно")
        case 2:
            print("два")
        case 3:
            print("три")
        case 4:
            print("четыре")
        case 5:
            print("пять")
        case 6:
            print("шесть")
        case 7:
            print("семь")
        case 8:
            print("восемь")
        case 9:
            print("девять")

    match a2:
        case 1 :
            print("учебное задание")
        case 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9:
            print("учебных задания")
        case 0 :
            print("учебных заданий")