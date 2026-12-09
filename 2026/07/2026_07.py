import utils as u
import numpy as np
from collections import defaultdict

run_on_test = False
input_file = "input"

if run_on_test:
    s="""A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""
    s="""SHOVEL is at 0,0
B is +1,-1 from X
B is between SHOVEL and X
"""
else:
    with open(input_file) as f:
        s=f.read()

# parse lines
lines = []
cs = {}
ds = defaultdict(list)
bs = defaultdict(list)
for l in s.strip().split('\n'):
    splits = l.split(" ")
    if "is at" in l:
        c = splits[0]
        x, y = splits[-1].split(',')
        cs[c] = np.array([int(x), int(y)])
    if "from" in l:
        X, Y = splits[0], splits[-1]
        x, y = splits[2].split(",")
        ds[X].append((Y, np.array([int(x), int(y)])))
        ds[Y].append((X, np.array([-int(x), -int(y)])))
    if "between" in l:
        M, A, B = splits[0], splits[-3], splits[-1]
        bs[M].append((M, A, B))
        bs[A].append((M, A, B))
        bs[B].append((M, A, B))


# find all relevant nodes:
def _find_all_nodes(t):
    q = {t}
    seen = set()        

    while len(q):
        n = q.pop()
        seen |= {n}
        if n in ds:
            for d in ds[n]:
                n2 = d[0]
                if n2 not in seen and n2 not in q:
                    q |= {n2}
        if n in bs:
            for b in bs[n]:
                for n2 in b:
                    if n2 not in seen and n2 not in q:
                        q |= {n2}
    return seen

ns = _find_all_nodes("SHOVEL")

def reduce(x):
    seen = set()
    for d in ds[x]:
        y, delta = d
        cy = cs[x] - delta
        cs[y] = cy
        # seen |= {y} | reduce(y)
    for M, A, B in bs[x]:
        if A in cs and B in cs:
            cs[M] = (cs[A] + cs[B])/2
            # seen |= {M} | reduce(M)
        if A in cs and M in cs:
                    cs[B] = cs[M] + (cs[M]-cs[A])
                    # seen |= {B} | reduce(B)
        if B in cs and M in cs:
                    cs[A] = cs[M] + (cs[M]-cs[B])
                    # seen |= {A} | reduce(A)
    return seen

for i in range(100):
    seen = set()
    for n in ns:
        if n in cs:
            print(n)
            seen |= {n}
            seen |= reduce(n) 
    ns = ns - seen
    if not len(ns): break

u.print_copy((int(cs['SHOVEL'][0]), int(cs['SHOVEL'][1])))

ns = _find_all_nodes("X")
print(len(ns))
for i in range(100):
    print(i)
    seen = set()
    for n in ns:
        if n in cs:
            print(n)
            seen |= {n}
            seen |= reduce(n) 
    ns = ns - seen
    if not len(ns): break

print(len(ns))
# u.print_copy((int(cs['X'][0]), int(cs['X'][1])))

# the are no pairs such that (n, x) are in ds and bs as well
res = []
for n in ns:
     if n in ds and n in bs:
          for x, _ in ds[n]:
               
            #    print(n, x)
               for m, a, b in bs[n]:
                    # print(n, x, m, a, b)
                    if n in (m, a, b) and x in (m, a, b):
                         res.append((n, x, m, a, b))
print(res)

# maybe if we construct more ds?

def trace(n, target, origin_n, seen=set(), d = np.array([0, 0])):
    seen |= {n}
    found = False
    for d in ds[n]:
        n2, d2 = d
        print('looking for', target, origin_n, n2)
        if n2 == target:
            print("FOUND")
            return True
        if n2 not in seen:
            if trace(n2, target, origin_n, seen):
                 found = True
    return found
               

for n in ns:
     if n in bs:
        for b in bs[n]:
            m, a, b = b
            if m in cs and a in ds and b in ds:
                print(m, m, a, b)
                trace(a, b, a)
            if a in cs and m in ds and b in ds:
                print(a, m, a, b)
                trace(m, b, m)
            if b in cs and m in ds and a in ds:
                print(b, m, a, b)
                trace(a, m, a)

print('////')
for n in ns:
     if n in ds:
          for n2, _ in ds[n]:
               if n in cs or n2 in cs:
                    print(n, n2)

# not able to find any closed loops.
# we can try and solve as series of equations

def build_A_b(coord):
    A = []
    b = []
    ind = {}
    for i, n in enumerate(ns):
        ind[n] = i
    seen = set()
    for n in ns:
        for n2, d in ds[n]:
            nset = tuple(sorted([n, n2]))
            if nset in seen: continue
            seen |= {nset}
            a = np.zeros(len(ns))
            a[ind[n]] = 1
            a[ind[n2]] = -1
            A.append(a)
            b.append(d[coord])
        for m, ax, bx in bs[n]:
            nset = tuple(sorted([m, ax, bx]))
            if nset in seen: continue
            seen |= {nset}
            a = np.zeros(len(ns))
            b_v = 0
            if m in cs:
                b_v -= cs[m][coord]
            else:
                a[ind[m]] = 1
            if ax in cs:
                b_v += 0.5*cs[ax][coord]
            else:
                a[ind[ax]] = -0.5
            if bx in cs:
                b_v += 0.5*cs[bx][coord]
            else:
                a[ind[bx]] = -0.5
            A.append(a)
            b.append(b_v)
    return A, b, ind

Ax, bx, ind = build_A_b(0)
Ay, by, ind = build_A_b(1)

def svd_partial_solve(A, b, rtol=None, dtol=1e-9):
    # full disclaimer, this function is claude
    # prompt was: I need to solve N lin equations, where only
    # some variables are determinable
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    m, n = A.shape

    U, s, Vt = np.linalg.svd(A, full_matrices=True)    # Vt is n x n

    # numerical rank
    if rtol is None:
        rtol = max(m, n) * np.finfo(float).eps
    r = int(np.sum(s > rtol * (s[0] if s.size else 0)))

    # minimum-norm (least-squares) solution: x = V_r Σ_r^-1 U_rᵀ b
    x = Vt[:r].T @ ((U[:, :r].T @ b) / s[:r])

    # null-space basis (n x (n-r)); zero rows = determined unknowns
    N = Vt[r:].T
    determined = np.linalg.norm(N, axis=1) < dtol

    residual = np.linalg.norm(A @ x - b)               # > 0 means inconsistent
    return x, determined, N, r, residual

x, detx, *_  = svd_partial_solve(Ax, bx)
print(x[ind['X']], detx[ind['X']])

y, dety, *_  = svd_partial_solve(Ay, by)
print(y[ind['X']], dety[ind['X']])
# print(A)
# print(b)

# clue: whether the reduction is run on ns relevant to X actually affect results
# should not be the case.

# can try simply building the matrix from input and solving.
ind = {}
Ax = []
bx = []
Ay = []
by = []
cs = {}
ds = defaultdict(list)
bs = defaultdict(list)
ns = set()
for l in s.strip().split('\n'):
    splits = l.split(" ")
    if "is at" in l:
        c = splits[0]
        x, y = splits[-1].split(',')
        cs[c] = np.array([int(x), int(y)])
        ns |= {c}
    if "from" in l:
        X, Y = splits[0], splits[-1]
        x, y = splits[2].split(",")
        ds[X].append((Y, np.array([int(x), int(y)])))
        ns |= {X, Y}
    if "between" in l:
        M, A, B = splits[0], splits[-3], splits[-1]
        bs[M].append((M, A, B))
        # bs[A].append((M, A, B))
        # bs[B].append((M, A, B))
        ns |= {M, A, B}

ind = {n: i for i, n in enumerate(ns)}
for n in cs:
    a = np.zeros(len(ns))
    a[ind[n]] = 1
    Ax.append(a)
    bx.append(cs[n][0])
    by.append(cs[n][1])
for n in ds:
    for d in ds[n]:
        a = np.zeros(len(ns))
        n2, d2 = d
        a[ind[n]] = 1
        a[ind[n2]]=-1
        Ax.append(a)
        bx.append(d2[0])
        by.append(d2[1])
for n in bs:
    for d in bs[n]:
        a = np.zeros(len(ns))
        m, a2, b2 = d
        a[ind[m]] = 1
        a[ind[a2]]=-1/2
        a[ind[b2]]=-1/2
        Ax.append(a)
        bx.append(0)
        by.append(0)

x, detx, *_  = svd_partial_solve(Ax, bx)
print(x[ind['X']], detx[ind['X']])
x, detx, *_  = svd_partial_solve(Ax, by)
print(x[ind['X']], detx[ind['X']])