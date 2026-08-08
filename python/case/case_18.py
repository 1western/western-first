
count = int(input("Enter count (100-999): "))

a1 = count // 100
a2 = count // 10 % 10
a3 = count % 10
a23 = count % 100 // 10

print(a1, a2, a3)
print(a23)

match a1:
    case 1:
        print("сто")
    case 2:
        print("двести")
    case 3:
        print("триста")
    case 4:
        print("четыреста")
    case 5:
        print("пятьсот")
    case 6:
        print("шестьсот")
    case 7:
        print("семьсот")
    case 8:
        print("восемьсот")
    case 9:
        print("девятьсот")

if a23 == 1:
    match count % 100:
        case 11:
            print("одинадцать")
        case 12:
            print("двенадцать")
        case 13:
            print("тринадцать")
        case 14:
            print("четырнадцать")
        case 15:
            print("пятнадцать")
        case 16:
            print("шестнадцать")
        case 17:
            print("семнадцать")
        case 18:
            print("восемнадцать")
        case 19:
            print("восемнадцать")
else:
    match a2:
        case 1:
            print("десять")
        case 2:
            print("двадцать")
        case 3:
            print("тридцать")
        case 4:
            print("сорок")
        case 5:
            print("пятьдесят")
        case 6:
            print("шестьдесят")
        case 7:
            print("семьдесят")
        case 8:
            print("восемьдесят")
        case 9:
            print("девяносто")

    match a3:
        case 0:
            print("")
        case 1:
            print("один")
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