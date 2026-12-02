import sys

data = sys.stdin.read().strip()

def get_distance_to_next(current, next):
    if waypoints.index(current) >= waypoints.index(next): 
        return 6 + waypoints.index(next) - waypoints.index(current)
    else: 
        return waypoints.index(next) - waypoints.index(current)

waypoints = "roygbv"
count = 0
current = waypoints[0]

for i in data: 
    count += get_distance_to_next(current, i)
    current = i
print(count)
