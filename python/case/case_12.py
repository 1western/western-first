import math

pi = 3.14159

element = int(input("enter the element (1 — radius R, 2 — diameter, 3 — length , 4 — area of a circle ):"))

value  = int(input("enter the value of element :"))

match element:
    case 1:
        print(f"the value of radius is {value}")
        print(f"the value of diameter is {2 * value}")
        print(f"the value of length is {2 * pi * value}")
        print(f"the value of area is {pi * value**2}")
    case 2:
        print(f"the value of radius is {value/2}")
        print(f"the value of diameter is {value}")
        print(f"the value of length is {2 * pi * (value/2)}")
        print(f"the value of area is {pi * (value/2) ** 2}")
    case 3:
        print(f"the value of radius is {value / (2 * pi)}")
        print(f"the value of diameter is { 2 * (value / (2 * pi))}")
        print(f"the value of length is {value}")
        print(f"the value of area is {pi * (value / (2 * pi)) ** 2}")
    case 4:
        print(f"the value of radius is {math.sqrt(value/pi)}")
        print(f"the value of diameter is {2 * math.sqrt(value/pi)}")
        print(f"the value of length is {2 * pi * math.sqrt(value/pi)}")
        print(f"the value of area is {value}")

