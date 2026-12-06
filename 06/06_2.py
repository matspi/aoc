import networkx as nx

G = nx.Graph()

with open("input_06.txt", "r") as f:
    for l in f.readlines():
        f, t = l.strip().split("-")

        for to in t.strip().split(","):
            G.add_edge(f, to.strip())

print(G)

fixed = [("1", (47, 30)), ("2", (29, 59)), ("3", (56, 35))]
target = "2026"

# fixed = [("1", (11, 20)), ("2", (10, 22)), ("3", (12, 20))]
# target = "7"

corners = [n for n in G if G.degree(n) == 2]

corner_1, corner_2 = corners[:2]
corner_edges = list(G[corner_1])

curr = corner_edges[0]
prev = corner_1

row = [corner_1, curr]

visited = set((corner_1, curr))

while G.degree(curr) != 2:
    for n in G[curr]:
        if n != prev and G.degree(n) <= 3:
            row.append(n)
            visited.add(n)
            prev = curr
            curr = n
            break

rows = [row]

while len(visited) != len(G):
    row = []
    for n in rows[-1]:
        for o in G[n]:
            if o not in visited:
                row.append(o)
                visited.add(o)
                break
    rows.append(row)

coords = {}
for r, row in enumerate(rows):
    for c, col in enumerate(row):
        coords[col] = (r, c)


def move(fixed_p, coord):
    fixed_1_id, fixed_1_coord = fixed_p
    f_x, f_y = fixed_1_coord

    x, y = coord[fixed_1_id]

    d_x, d_y = f_x - x, f_y - y

    for c in coord:
        coord[c] = (coord[c][0] + d_x, coord[c][1] + d_y)
    return coord


def mirror(coord, x, y):
    for c in coord:
        coord[c] = (coord[c][0] * x, coord[c][1] * y)
    return coord


def match(coord):
    fixed_p = fixed[0]
    coord = move(fixed_p, coord)
    for fixed_p in fixed:
        fixed_1, fixed_c = fixed_p
        if coord[fixed_1] != fixed_c:
            return False

    return True


for x in [-1, 1]:
    for y in [-1, 1]:
        c = mirror(coords.copy(), x, y)
        if match(c):
            print(c[target])
pass
