import sys

data = sys.stdin.read().strip()

def get_distance_to_next(current, next):
    if waypoints.index(current) >= waypoints.index(next): 
        return 6 + waypoints.index(next) - waypoints.index(current)
    else: 
        return waypoints.index(next) - waypoints.index(current)
        
waypoints = "roygbv"
waypoints_reversed = "rvbgyo"
steps = 0
current = waypoints[0]

waypoint_count = dict.fromkeys(waypoints_reversed, 0)
for i in data: 
    waypoint_count[i] += 1

updated_input = ""
for color, count in waypoint_count.items():
    updated_input += color * count

for i in updated_input:
    steps += (get_distance_to_next(current, i))
    current = i
    

print(steps)

