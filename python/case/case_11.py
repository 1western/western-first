
location = input("enter the location (""N"" is north, ""W"" is west, ""S"" is south, ""E"" is east) : ")

n1 = int(input("Enter the command N1 (1 — turn left, -1 — turn right, 2 — turn 180◦): "))
n2 = int(input("Enter the command N2 (1 — turn left, -1 — turn right, 2 — turn 180◦): "))

match location:
    case "N":
        if (n1 + n2) == -2 or (n1 + n2) == 2  :
            current_location = "S"
        elif (n1 + n2) == 3  :
            current_location = "E"
        elif (n1 + n2) == 1 :
            current_location = "W"
        else:
            current_location = "N"
    case "E":
        if (n1 + n2) == -2 or (n1 + n2) == 2:
            current_location = "W"
        elif (n1 + n2) == 3:
            current_location = "S"
        elif (n1 + n2) == 1:
            current_location = "N"
        else:
            current_location = "E"
    case "W":
        if (n1 + n2) == -2 or (n1 + n2) == 2:
            current_location = "E"
        elif (n1 + n2) == 3:
            current_location = "N"
        elif  (n1 + n2) == 1:
            current_location = "S"
        else:
            current_location = "W"
    case "S":
        if (n1 + n2) == -2 or (n1 + n2) == 2:
            current_location = "N"
        elif (n1 + n2) == 3:
            current_location = "W"
        elif (n1 + n2) == 1:
            current_location = "E"
        else:
            current_location = "S"



print(f"current location {current_location}")




