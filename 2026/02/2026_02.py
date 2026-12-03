import utils as u
from collections import defaultdict

run_on_test = Falsep
input_file = "input"

if run_on_test:
    s="""roygbvroygbvroygbv"""
else:
    with open(input_file) as f:
        s=f.read()

# parse lines
lines = []
for l in s.strip():
    lines.append(l)

p = {c: i for i, c in enumerate("roygbv")}
pos=0
dist = 0
for o in lines:
    d = (p[o] - pos) % 6 if p[o] != pos else 6
    pos = p[o]
    dist += d
    print(o, p[o], pos, d, dist)

u.print_copy(dist)

# part 2
counts = defaultdict(lambda: 0)
for o in lines:
    counts[o] += 1


s = {k for k in counts}
pos = 'r'
counts[pos] += 1
total_dist = 0
prog = ''
while len(s) > 0:
    total_dist += (counts[pos] -1)*6
    prog += pos * counts[pos]
    s.remove(pos)
    if len(s) < 1: break
    dists = sorted([(x, (p[x]-p[pos]) % 6) for x in s], key=lambda x: x[1])
    move = dists[-1]
    print(move)
    total_dist += move[1]
    pos = move[0]
    
u.print_copy(prog)
u.print_copy(total_dist)
