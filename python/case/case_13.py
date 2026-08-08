import math

element = int(input("enter the element (1 — leg a, 2 — hypotenuse , 3 — height , 4 — area   ):"))

value  = int(input("enter the value of element :"))

match element:
    case 1:
        c = value*math.sqrt(2)
        print(f"hypotenuse : {c}")
        h = c / 2
        print(f"height : {h}")
        s = (c * h) / 2
        print(f"area : {s}")
    case 2:
        a = value / math.sqrt(2)
        print(f"leg : {a}")
        h = value / 2
        print(f"height : {h}")
        s = (value * h) / 2
        print(f"area : {s}")
    case 3:
        c = 2 * value
        a = c / math.sqrt(2)
        print(f"leg : {a}")
        print(f"hypotenuse : {c}")
        s = (value * c) / 2
        print(f"area : {s}")
    case 4:
        c = 2 * math.sqrt(value)
        h = c / 2
        a = c / math.sqrt(2)
        print(f"leg : {a}")
        print(f"hypotenuse : {c}")
        print(f"height : {h}")


