import utils as u
import numpy as np 
from math import isqrt, ceil
from functools import cache

run_on_test = False
input_file = "input"

if run_on_test:
    s="""Seed: abcde
Password start: 60
Password length: 8"""
else:
    with open(input_file) as f:
        s=f.read()

# parse lines
lines = []
lines = s.strip().split('\n')
seed = lines[0].split(' ')[-1]
start = int(lines[1].split(' ')[-1])
length = int(lines[2].split(' ')[-1])
L = len(seed)

def n_val(x): return 0.5*(-1 + np.sqrt(1+8*x))
def n_lenght(x): return x/2*(x+1)

@cache
def c_n(n):
    if n < L:
        return seed[n]

    n_batch = np.ceil(n_val(1+n-L))
    n_in_batch = n_lenght(n_batch) + L - n 
    original_pos = int((n_batch - 1) + (n_in_batch - 1))
    return c_n(original_pos)
    print(n_batch, n_in_batch, original_pos)

u.print_copy(''.join(c_n(c) for c in range(start-1, start+length-1)))
start += 100000000000000
u.print_copy(''.join(c_n(c) for c in range(start-1, start+length-1)))
