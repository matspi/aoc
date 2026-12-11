import re
from math import inf

ADD = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)")
IF = re.compile(r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc) if acc ([<>]) (-?\d+)")

stmts = []
with open("input_11.txt", "r") as f:
    for stmt in f.readlines():
        stmts.append(stmt.strip())

stmts = reversed(stmts)


def split(ids, l, h):
    ret_val = []
    for i in ids:
        if max(i[0], l) <= min(i[1], h):
            ret_val.append([max(i[0], l), min(i[1], h)])
    return ret_val


def merge(ids):
    ret_val = []
    for l, h in sorted(ids):
        if ret_val and l <= ret_val[-1][1] + 1:
            ret_val[-1][1] = max(ret_val[-1][1], h)
        else:
            ret_val.append([l, h])
    return ret_val


ids = [[2026, 2026]]
for s in stmts:
    if ADD.fullmatch(s):
        m = ADD.match(s)
        if m.group(1):
            a = int(m.group(1))
            for i in ids:
                i[0] -= a
                i[1] -= a
        else:
            s = int(m.group(2))
            for i in ids:
                l = i[0]
                i[0] = s - i[1]
                i[1] = s - l

        pass
    elif IF.fullmatch(s):
        then_ids = []
        m = IF.match(s)
        if m.group(1):
            a = int(m.group(1))
            for i in ids:
                then_ids.append([i[0] - a, i[1] - a])
        else:
            s = int(m.group(2))
            for i in ids:
                then_ids.append([s - i[1], s - i[0]])

        gl = m.group(3)
        c = int(m.group(4))

        new_ids = []
        if gl == "<":
            left = split(then_ids, -inf, c - 1)
            right = split(ids, c, inf)
            new_ids.extend(left)
            new_ids.extend(right)
        else:
            left = split(ids, -inf, c)
            right = split(then_ids, c + 1, inf)
            new_ids.extend(left)
            new_ids.extend(right)

        ids = new_ids
    ids = merge(ids)
    pass


ans = 0

for l, h in ids:
    ans += h - l + 1

print(ans)
