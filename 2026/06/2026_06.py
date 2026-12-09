import utils as u
from collections import defaultdict
import math
import heapq

run_on_test = False
input_file = "input"

if run_on_test:
    s="""7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
    fixed_points = {
        '1': (11,20),
        '2': (10,22),
        '3': (12,20)
    }
    target = '7'

else:
    with open(input_file) as f:
        s=f.read()
    fixed_points = {
            '1': (47,30),
            '2': (29,59),
            '3': (56,35)
        }
    target = '2026'

# parse lines
g = defaultdict(set)
for l in s.strip().split('\n'):
    a, b = l.split('-')
    ns = set(b.split(','))
    g[a] |= ns
    for n in ns:
        g[n] |= {a}

 # find corner
for c in g:
    if len(g[c]) == 2: break

center_i = int(math.sqrt(len(g)) // 2)
checked = set()
for i in range(center_i):
    checked |= {c}
    next_ns = g[c] - checked
    c = (set.intersection(*[g[n] for n in next_ns]) - checked).pop()
    checked |= next_ns

center = c
u.print_copy(c)

# find distances
pq = []
for n in g[target]:
    heapq.heappush(pq, (1, n))
seen = {target}
dists = {}
while len(pq):
    d, n = heapq.heappop(pq)
    if n in ['1', '2', '3']:
        dists[n] = d
        if '1' in dists and '2' in dists and '3' in dists:
            break
    for n2 in g[n]:
        if n2 in seen: continue
        heapq.heappush(pq, (d+1, n2))
        seen |= {n2}

print(dists)

closest_point, smallest_dist = min(dists.items(), key = lambda x: x[1])

x0, y0 = fixed_points[closest_point]
def _d(i, point):
    x, y = fixed_points[i]
    return abs(point[0]-x)+abs(point[1]-y)
for i in range(smallest_dist+1):
    for x, y in [(x0 + smallest_dist - i, y0 + i), (x0 - smallest_dist + i, y0 + i), (x0 + smallest_dist - i, y0 - i), (x0 - smallest_dist + i, y0 - i)]:
        if _d('1', (x, y))==dists['1'] and _d('2', (x, y))==dists['2'] and _d('3', (x, y))==dists['3']:
            print(x, y)

# not unique. Triangulation on Manhattan dist not guaranteed unique ...
# alt: find coords of all points

# find a corner
for c in g:
    if len(g[c]) == 2: break

# find arbitrary edge
for n in g[c]:
    if len(g[c]) == 3:
        break

print(c, n)

# define arbitrary orientation
n2c = {c: (0, 0), n:(1, 0)}
c2n = {c: n for n, c  in n2c.items()}
seen = {c, n}
edge = int(math.sqrt(len(g)))

for x in range(1, edge-1):
    ns = [n for n in g[c2n[(x, 0)]] if n not in n2c]
    for n in ns:
        if len(g[n] - seen) < 3 :
            break
    n2c[n] = (x+1, 0)
    c2n[(x+1,0)] = n
    seen |= {n}

for y in range(1, edge):
    for x in range(0, edge):
        ns = [n for n in g[c2n[(x, y-1)]] if n not in n2c]
        if len(ns) > 1:
            print("!!!!!")
        n = ns.pop()
        n2c[n] = (x, y)
        c2n[(x,y)] = n
        seen |= {n}


d12x_f = fixed_points['1'][0]-fixed_points['2'][0]
d12y_f = fixed_points['1'][1]-fixed_points['2'][1]
d12x_c = n2c['1'][0]-n2c['2'][0]
d12y_c = n2c['1'][0]-n2c['2'][0]

flip_xy = abs(d12x_f) != abs(d12x_c)

if flip_xy:
    for k, v in n2c.items():
        n2c[k] = (v[1], v[0])

d12x_c = n2c['1'][0]-n2c['2'][0]
d12y_c = n2c['1'][1]-n2c['2'][1]
assert(abs(d12x_f) == abs(d12x_c) and abs(d12y_f) == abs(d12y_c))

flip_x = d12x_f != d12x_c
if flip_x:
    for k, v in n2c.items():
            n2c[k] = (-v[0], v[1])

flip_y = d12y_f != d12y_c
if flip_y:
    for k, v in n2c.items():
            n2c[k] = (v[0], -v[1])

d12x_c = n2c['1'][0]-n2c['2'][0]
d12y_c = n2c['1'][1]-n2c['2'][1]

assert(d12x_f == d12x_c and d12y_f == d12y_c)

t_x = fixed_points['1'][0] - n2c['1'][0]
t_y = fixed_points['1'][1] - n2c['1'][1]

for k, v in n2c.items():
            n2c[k] = (v[0]+t_x, v[1]+t_y)

assert(n2c['1'] == fixed_points['1'])
assert(n2c['2'] == fixed_points['2'])
assert(n2c['3'] == fixed_points['3'])

u.print_copy(n2c[target])

# print('-')
# print(fixed_points['1'][0]-fixed_points['2'][0])
# print(fixed_points['1'][1]-fixed_points['2'][1])
# print(n2c['1'][0]-n2c['2'][0])
# print(n2c['1'][1]-n2c['2'][1])
# print('-')
# print(fixed_points['1'][0]-fixed_points['3'][0])
# print(fixed_points['1'][1]-fixed_points['3'][1])
# print(n2c['1'][0]-n2c['3'][0])
# print(n2c['1'][1]-n2c['3'][1])