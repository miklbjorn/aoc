import utils as u

run_on_test = False
input_file = "input"

if run_on_test:
    s="""#######
#######
#######
#######
#######
#######
#######"""
else:
    with open(input_file) as f:
        s=f.read()

# parse grid
grid = []
for l in s.strip().split('\n'):
    grid.append(list(l.strip()))
assert all([len(l1) == len(l2) for l1, l2 in zip(grid[:-1], grid[1:])])
X, Y = len(grid[0]), len(grid)

count = 0
for x in range(X-1):
    for y in range(Y-1):
        if grid[x][y] == "#":
            for d in range(1, min(X-x, Y-y)):
                if grid[x+d][y]=="#" and grid[x+d][y+d] =="#" and grid[x][y+d]=="#":
                    count += 1
u.print_copy(count)

count = 0
for x in range(X-1):
    for y in range(Y-1):
        if grid[x][y] == "#":
            for dx in range(1, X-x):
                for dy in range(0, Y-y):
                    try:
                        if x-dy >= 0: 
                            if grid[x+dx][y+dy]=="#" and grid[x+dx-dy][y+dx+dy] =="#" and grid[x-dy][y+dx]=="#":
                                count += 1
                    except IndexError:
                        pass
                        

u.print_copy(count)