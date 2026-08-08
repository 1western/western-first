c = input("enter the way (""N"" is north, ""W"" is west, ""S"" is south, ""E"" is east) : ")

command = int(input("Enter the command (0 — continue moving, 1 — turn left, -1 — turn right): "))


match command:
    case 0:
        print(f"Continue moving on {c}")
    case 1:
        if c == "N":
            print(f"{c} turn left to W")
            c = "W"
        elif c == "W":
            print(f"{c} turn left to S")
        elif c == "S":
            print(f"{c} turn left to E")
        else:
            print(f"{c} turn left to N")
    case -1:
        if c == "N":
            print(f"{c} turn right to E")
        elif c == "W":
            print(f"{c} turn right to N")
        elif c == "S":
            print(f"{c} turn right to W")
        else:
            print(f"{c} turn right to S")


