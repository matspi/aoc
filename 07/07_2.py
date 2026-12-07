import re
import sympy as sp

AT = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
FROM = re.compile(r"([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)")
BETW = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

hints = []
with open("input_07.txt", "r") as f:
    for l in f.readlines():
        l = l.strip()
        if AT.match(l):
            m = AT.match(l)
            hints.append(("at", m[1], int(m[2]), int(m[3])))
        elif FROM.match(l):
            m = FROM.match(l)
            hints.append(("from", m[1], int(m[2]), int(m[3]), m[4]))
        elif BETW.match(l):
            m = BETW.match(l)
            hints.append(("betw", m[1], m[2], m[3]))
        else:
            pass

print(hints)

positions = {}

names = set()

for h, *rest in hints:
    if h == "at":
        p, x, y = rest
        names.add(p)
    if h == "from":
        p, x, y, o = rest
        names.add(p)
        names.add(o)
    if h == "betw":
        p, a, b = rest
        names.add(p)
        names.add(a)
        names.add(b)

print(names)

eqs = []
for h, *rest in hints:
    if h == "at":
        p, x, y = rest
        eqs.append(sp.Eq(sp.Symbol(f"{p}_x"), x))
        eqs.append(sp.Eq(sp.Symbol(f"{p}_y"), y))
    if h == "from":
        p, x, y, o = rest

        eqs.append(sp.Eq(sp.Symbol(f"{p}_x"), sp.Symbol(f"{o}_x") + x))
        eqs.append(sp.Eq(sp.Symbol(f"{p}_y"), sp.Symbol(f"{o}_y") + y))

    if h == "betw":
        p, a, b = rest
        eqs.append(
            sp.Eq(sp.Symbol(f"{p}_x"), (sp.Symbol(f"{a}_x") + sp.Symbol(f"{b}_x")) / 2)
        )
        eqs.append(
            sp.Eq(sp.Symbol(f"{p}_y"), (sp.Symbol(f"{a}_y") + sp.Symbol(f"{b}_y")) / 2)
        )

syms = set()
for a in ["x", "y"]:
    syms.update([sp.Symbol(f"{n}_{a}") for n in names])

syms = list(syms)
(sol,) = sp.linsolve(eqs, list(syms))

i = syms.index(sp.Symbol("SHOVEL_x"))
j = syms.index(sp.Symbol("SHOVEL_y"))

print(sol[i], sol[j])

i = syms.index(sp.Symbol("X_x"))
j = syms.index(sp.Symbol("X_y"))

print(sol[i], sol[j])
