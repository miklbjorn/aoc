import utils as u
import math 

run_on_test = False
input_file = "input"

if run_on_test:
    s="""rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
else:
    with open(input_file) as f:
        s=f.read()

# parse lines
lines = []
for l in s.strip().split('\n'):
    lines.append(l)

def min_instr(code):
    cs = {(i, c) for i, c in enumerate(code) if c != "?"}
    i = 1
    while True:
        cons = {}
        failed = False
        for c in cs:
            index = c[0] % i
            if index in cons and cons[index] != c[1]:
                i += 1
                failed = True
                break
            else:
                cons[index] = c[1]
        if not failed:
            return i      

u.print_copy(sum(min_instr(l) for l in lines))

new_input = "".join(lines)
u.print_copy(min_instr(new_input))