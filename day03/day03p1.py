import sys

data = sys.stdin.read().strip()

lines = data.splitlines()

x_limit = len(lines[0])
y_limit = len(lines)

def is_square(x1, y1, x2, y2):
    return (lines[x1][y1] == '#' and lines[x1][y2] == '#' and lines[x2][y1] == '#' and lines[x2][y2] == '#') 

def find_squares(x1, y1): 
    squares = 0
    x2 = x1+1
    y2 = y1+1
    while (x2 < x_limit and y2 < y_limit): 
        if (is_square(x1, y1, x2, y2)): 
            squares +=1
        x2+=1
        y2+=1
    return squares

total_squares = 0
for x in range(0, x_limit):
    for y in range(0, y_limit):
        total_squares += find_squares(x, y)
print(total_squares)
