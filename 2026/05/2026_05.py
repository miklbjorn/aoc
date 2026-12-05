import utils as u
import re

pattern = re.compile(r'\[(\d*)([^\d\]]*)(\d*)\]')



run_on_test = False
input_file = "input"

if run_on_test:
    s="""[9] [*9] [/2] [1->9] [oct] [bksp]"""
else:
    with open(input_file) as f:
        s=f.read()

def parse(s):
    out = []
    for left, op, right in pattern.findall(s):
        if left and right:                                  # e.g. [1->3]
            out.append((op, (int(left), int(right))))
        elif right:                                     # e.g. [9], [*2]
            out.append((op, int(right)))
        elif left:
            out.append((op, int(left)))
        else:
            out.append((op, -1))
    return out

cmds = parse(s)
print(cmds)

def apply(cmd, num):
    op, arg = cmd[0], cmd[1]
    if op == '':
        if num == 0: return arg
        return 10*num + arg
    if op =='*': return num*arg
    if op =='/': return num//arg
    if op == 'bksp': return num // 10
    if op == 'oct': return int(format(num, 'o'))
    if op == '->': return int(str(num).replace(str(arg[0]), str(arg[1])))

new_n, old_n = {0}, set()

for i in range(3):
    old_n = old_n | new_n
    new_n = {apply(cmd, n) for cmd in cmds for n in new_n}
    new_n = new_n - old_n
    print(i, new_n, old_n)

u.print_copy(sum(x for x in new_n | old_n))

# part 2: find ALL possible numbers, cmds yielding number over 4 digits do nothing
def modified_apply(cmd, n):
    new_n = apply(cmd, n)
    if new_n > 9999: return n
    return new_n

new_n, old_n = {0}, set()
i = 0
while len(new_n) > 0:
    i += 1
    old_n = old_n | new_n
    new_n = {modified_apply(cmd, n) for cmd in cmds for n in new_n}
    new_n = new_n - old_n
    print(i, new_n, old_n)
    if i > 1e3: break
print(i)
u.print_copy(sum(x for x in new_n | old_n))
