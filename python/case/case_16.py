age = int(input("Enter your age: "))


if age >= 20 and age <= 69:
    a1 = age // 10
    a2 = age % 10
    match a1:
        case 2:
            word1 = "двадцать"
        case 3:
            word1 = "тридцать"
        case 4:
            word1 = "сорок"
        case 5:
            word1 = "пятьдесят"
        case 6:
            word1 = "шестьдесят"

    match a2:
        case 0:
            word2 = ""
        case 1:
            word2 = "один"
        case 2:
            word2 = "два"
        case 3:
            word2 = "три"
        case 4:
            word2 = "четыре"
        case 5:
            word2 = "пять"
        case 6:
            word2 = "шесть"
        case 7:
            word2 = "семь"
        case 8:
            word2 = "восемь"
        case 9:
            word2 = "девять"

    match a2:
        case 0 | 5 | 6 | 7 | 8 | 9:
            word3 = "лет"
        case 1:
            word3 = "год"
        case 2 | 3| 4:
            word3 = "года"

print(f"{word1} {word2} {word3}")