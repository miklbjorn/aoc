import utils as u
from collections import defaultdict
import math

run_on_test = False
input_file = "input"

if run_on_test:
    s="""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
else:
    with open(input_file) as f:
        s=f.read()

# parse lines
lines = []
for l in s.strip().split('\n'):
    lines.append(int(l))

counts = defaultdict(lambda: 0)

for x in lines:
    counts[x] += 1

sorted_vals = sorted([(k, v) for k,v in counts.items()], key=lambda x: x[1])

# part 1: most common items
p = [k for (k, v) in sorted_vals[-3:]]
u.print_copy(math.prod(p))

# part 2: least common items
p = [k for (k, v) in sorted_vals[:3]]
u.print_copy(math.prod(p))
