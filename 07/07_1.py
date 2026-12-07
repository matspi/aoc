import re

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
        if FROM.match(l):
            m = FROM.match(l)
            hints.append(("from", m[1], int(m[2]), int(m[3]), m[4]))
        if BETW.match(l):
            m = BETW.match(l)
            hints.append(("betw", m[1], m[2], m[3]))


print(hints)

positions = {}

while "SHOVEL" not in positions:
    for h, *rest in hints:
        if h == "at":
            p, x, y = rest
            positions[p] = (x, y)
        if h == "from":
            p, x, y, o = rest
            if p in positions:
                px, py = positions[p]
                positions[o] = (px - x, py - y)
            if o in positions:
                ox, oy = positions[o]
                positions[p] = (ox + x, oy + y)

        if h == "betw":
            p, a, b = rest
            if a in positions and b in positions:
                ax, ay = positions[a]
                bx, by = positions[b]
                positions[p] = ((ax + bx) / 2, (ay + by) / 2)

        pass


print(positions["SHOVEL"])
print(positions["X"])
