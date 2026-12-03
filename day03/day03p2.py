import sys

data = sys.stdin.read().strip()

lines = data.splitlines()

x_limit = len(lines) 
y_limit = len(lines[0]) 

def is_hash(x, y):
    if x < 0 or x >= x_limit or y < 0 or y >= y_limit:
        return False
    return lines[x][y] == '#'

def find_squares(x1, y1):
    squares = 0
    for x2 in range(0, x_limit):
        for y2 in range(0, y_limit):
            if (x1 == x2 and y1 == y2) or not is_hash(x2, y2):
                continue
            # rotate 90 degrees
            dx = x2 - x1
            dy = y2 - y1
            if is_hash(x2 - dy, y2 + dx) and is_hash(x1 - dy, y1 + dx):
                squares += 1
    return squares

total_squares = 0
for x in range(0, x_limit):
    for y in range(0, y_limit):
        if is_hash(x, y):
            total_squares += find_squares(x, y)

print(total_squares // 4)
