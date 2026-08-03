v = int(input("Enter the speed V of the boat on the lake: "))
u = int(input("Enter the speed U of the river: "))

t_lake = int(input("Enter the travel time T for lake: "))
t_river = int(input("Enter the travel time R for river: "))

speed_lake = v
speed_river = v - u

print(f"The speed of a boat on the lake: {speed_lake}")
print(f"The speed of a boat against the river current: {speed_river}")

way_lake = t_lake * speed_lake
way_river = t_river * speed_river

print(f"The way of a boat downstream is: {way_lake}")
print(f"The way of a boat against the river is: {way_river}")

s = way_lake + way_river
print(f"Total distance S: {s}")