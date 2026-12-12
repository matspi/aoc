from itertools import combinations

import networkx as nx

rooms_rec = {}
rooms_mund = {}
rooms_door = {}

with open("input_12.txt", "r") as f:
    l = f.readline().strip()

    while l != "":
        room = l.replace("Room", "")
        room = room.replace('"', "")
        room = room.replace(":", "")
        room = room.strip()

        l = f.readline()
        l = f.readline().strip()
        rows = []
        while l:
            rows.append(l)
            l = f.readline().strip()
        rooms_rec[room] = rows

        l = f.readline().strip()
        rows = []
        while l:
            rows.append(l)
            l = f.readline().strip()
        rooms_mund[room] = rows

        l = f.readline().strip()
        l = f.readline().strip()

r = list(rooms_mund.values())[0]
NUM_ROWS = len(r)
NUM_COLS = len(r[0])

MIDS = {
    "U": (0, NUM_COLS // 2),
    "L": (NUM_ROWS // 2, 0),
    "D": (NUM_ROWS - 1, NUM_COLS // 2),
    "R": (NUM_ROWS // 2, NUM_COLS - 1),
}


def room_dist(room):
    G = nx.Graph()
    for r, l in enumerate(room):
        for c, t in enumerate(l):
            if t == "#":
                continue
            G.add_node((r, c))
            if (r - 1, c) in G:
                G.add_edge((r, c), (r - 1, c))
            if (r, c - 1) in G:
                G.add_edge((r, c), (r, c - 1))

    ret_val = {}
    for i, o in combinations(MIDS.keys(), 2):
        if nx.has_path(G, MIDS[i], MIDS[o]):
            l = nx.dijkstra_path_length(G, MIDS[i], MIDS[o])
            ret_val[(i, o)] = l + 1

    return ret_val


for r in rooms_mund:
    rooms_door[r] = room_dist(rooms_mund[r])
    pass


def replace(room, doors):
    G = nx.Graph()
    for r, l in enumerate(room):
        for c, new_room in enumerate(l):
            for i, o in doors[new_room]:
                G.add_node((r, c))
                l = doors[new_room][(i, o)]
                G.add_edge((r, c, i), (r, c, o), weight=l)
            G.add_edge((r, c, "R"), (r, c + 1, "L"), weight=0)
            G.add_edge((r, c, "D"), (r + 1, c, "U"), weight=0)

    ret_val = {}
    for i, o in combinations(MIDS.keys(), 2):
        a = (*MIDS[i], i)
        b = (*MIDS[o], o)
        if a in G and b in G and nx.has_path(G, a, b):
            ret_val[(i, o)] = nx.dijkstra_path_length(G, a, b)
    return ret_val


doors = rooms_door
for i in range(9):
    new_doors = {}
    for r in rooms_rec:
        new_doors[r] = replace(rooms_rec[r], doors)

    doors = new_doors
    print(i, doors["T"][("L", "R")] - 1)
