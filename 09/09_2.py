from collections import deque
import enum

import networkx as nx


class HAS_TRACE(enum.Enum):
    UNKNOWN = 0
    TRACE = 1
    NO_TRACE = 2


G = nx.Graph()
with open("input_09.txt", "r") as f:
    lines = f.readlines()

NUM_LINES = len(lines)
NUM_TILES = len(lines[0].strip())
for r, l in enumerate(lines):
    row = []
    for c, t in enumerate(l.strip()):
        G.add_node((r, c), tile=t)

        if r > 0:
            G.add_edge((r, c), (r - 1, c), trace=HAS_TRACE.UNKNOWN)
        if r == 0:
            G.add_edge((r, c), (r - 1, c), trace=HAS_TRACE.NO_TRACE)
        if r < NUM_LINES - 1:
            G.add_edge((r, c), (r + 1, c), trace=HAS_TRACE.UNKNOWN)
        if r == NUM_LINES - 1:
            G.add_edge((r, c), (r + 1, c), trace=HAS_TRACE.NO_TRACE)
        if c > 0:
            G.add_edge((r, c), (r, c - 1), trace=HAS_TRACE.UNKNOWN)
        if c == 0:
            G.add_edge((r, c), (r, c - 1), trace=HAS_TRACE.NO_TRACE)
        if c < NUM_TILES - 1:
            G.add_edge((r, c), (r, c + 1), trace=HAS_TRACE.UNKNOWN)
        if c == NUM_TILES - 1:
            G.add_edge((r, c), (r, c + 1), trace=HAS_TRACE.NO_TRACE)


def set_tile(r, c, t):
    if t == "#":
        for e in G[(r, c)]:
            G[(r, c)][e]["trace"] = HAS_TRACE.NO_TRACE
    elif t == "|":
        G[(r, c)][(r - 1, c)]["trace"] = HAS_TRACE.TRACE
        G[(r, c)][(r + 1, c)]["trace"] = HAS_TRACE.TRACE
        G[(r, c)][(r, c - 1)]["trace"] = HAS_TRACE.NO_TRACE
        G[(r, c)][(r, c + 1)]["trace"] = HAS_TRACE.NO_TRACE
    elif t == "-":
        G[(r, c)][(r - 1, c)]["trace"] = HAS_TRACE.NO_TRACE
        G[(r, c)][(r + 1, c)]["trace"] = HAS_TRACE.NO_TRACE
        G[(r, c)][(r, c - 1)]["trace"] = HAS_TRACE.TRACE
        G[(r, c)][(r, c + 1)]["trace"] = HAS_TRACE.TRACE
    elif t == "F":
        G[(r, c)][(r - 1, c)]["trace"] = HAS_TRACE.NO_TRACE
        G[(r, c)][(r + 1, c)]["trace"] = HAS_TRACE.TRACE
        G[(r, c)][(r, c - 1)]["trace"] = HAS_TRACE.NO_TRACE
        G[(r, c)][(r, c + 1)]["trace"] = HAS_TRACE.TRACE
    elif t == "7":
        G[(r, c)][(r - 1, c)]["trace"] = HAS_TRACE.NO_TRACE
        G[(r, c)][(r + 1, c)]["trace"] = HAS_TRACE.TRACE
        G[(r, c)][(r, c - 1)]["trace"] = HAS_TRACE.TRACE
        G[(r, c)][(r, c + 1)]["trace"] = HAS_TRACE.NO_TRACE
    elif t == "L":
        G[(r, c)][(r - 1, c)]["trace"] = HAS_TRACE.TRACE
        G[(r, c)][(r + 1, c)]["trace"] = HAS_TRACE.NO_TRACE
        G[(r, c)][(r, c - 1)]["trace"] = HAS_TRACE.NO_TRACE
        G[(r, c)][(r, c + 1)]["trace"] = HAS_TRACE.TRACE
    elif t == "J":
        G[(r, c)][(r - 1, c)]["trace"] = HAS_TRACE.TRACE
        G[(r, c)][(r + 1, c)]["trace"] = HAS_TRACE.NO_TRACE
        G[(r, c)][(r, c - 1)]["trace"] = HAS_TRACE.TRACE
        G[(r, c)][(r, c + 1)]["trace"] = HAS_TRACE.NO_TRACE

    G.nodes[(r, c)]["tile"] = t


for r, l in enumerate(lines):
    row = []
    for c, t in enumerate(l.strip()):
        cell = G[(r, c)]
        set_tile(r, c, t)


def show():
    for r in range(NUM_LINES):
        row = "".join([G.nodes[(r, c)]["tile"] for c in range(NUM_TILES)])
        print(row)
    print()


def derive_tile(r, c):
    possible = [HAS_TRACE.UNKNOWN, HAS_TRACE.TRACE]
    if (
        G[(r, c)][(r - 1, c)]["trace"] in possible
        and G[(r, c)][r + 1, c]["trace"] in possible
    ):
        set_tile(r, c, "|")
    elif (
        G[(r, c)][(r, c - 1)]["trace"] in possible
        and G[(r, c)][r, c + 1]["trace"] in possible
    ):
        set_tile(r, c, "-")
    elif (
        G[(r, c)][(r + 1, c)]["trace"] in possible
        and G[(r, c)][r, c + 1]["trace"] in possible
    ):
        set_tile(r, c, "F")
    elif (
        G[(r, c)][(r + 1, c)]["trace"] in possible
        and G[(r, c)][r, c - 1]["trace"] in possible
    ):
        set_tile(r, c, "7")
    elif (
        G[(r, c)][(r - 1, c)]["trace"] in possible
        and G[(r, c)][r, c + 1]["trace"] in possible
    ):
        set_tile(r, c, "L")
    elif (
        G[(r, c)][(r - 1, c)]["trace"] in possible
        and G[(r, c)][r, c - 1]["trace"] in possible
    ):
        set_tile(r, c, "J")


unkown_cells = deque()
for r in range(NUM_LINES):
    for c in range(NUM_TILES):
        unkown_cells.append((r, c))


def derive():
    while len(unkown_cells):
        c = unkown_cells.popleft()

        num_traces = sum([G.edges[e]["trace"] == HAS_TRACE.TRACE for e in G.edges(c)])
        num_unkown = sum([G.edges[e]["trace"] == HAS_TRACE.UNKNOWN for e in G.edges(c)])

        x, y = c

        if num_traces == 2 and num_unkown != 0:
            unkown_edges = [
                e for e in G.edges(c) if G.edges[e]["trace"] == HAS_TRACE.UNKNOWN
            ]
            for e in unkown_edges:
                G.edges[e]["trace"] = HAS_TRACE.NO_TRACE

            unkown_cells.append((x, y))
            unkown_cells.append((x - 1, y))
            unkown_cells.append((x + 1, y))
            unkown_cells.append((x, y - 1))
            unkown_cells.append((x, y + 1))
            return True

        if num_traces + num_unkown == 2 and G.nodes[c]["tile"] == ".":
            x, y = c
            derive_tile(x, y)
            unkown_cells.append((x, y))
            unkown_cells.append((x - 1, y))
            unkown_cells.append((x + 1, y))
            unkown_cells.append((x, y - 1))
            unkown_cells.append((x, y + 1))
            return True
    return False


def count():
    cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, ".": 0, "#": 0}

    total = 0
    for r in range(NUM_LINES):
        for c in range(NUM_TILES):
            t = G.nodes[(r, c)]["tile"]
            total += cost[t] * (1 + r + c * 1000)

    return total


def prevent_loop():
    traces = nx.Graph()
    for u, v in G.edges:
        if G[u][v]["trace"] == HAS_TRACE.TRACE:
            traces.add_edge(u, v)

    for already_connected in nx.connected_components(traces):
        reachable = []
        for n in already_connected:
            reachable.append(n)

        for u, v in G.edges:
            if G[u][v]["trace"] == HAS_TRACE.UNKNOWN:
                if u in reachable and v in reachable:
                    G.edges[u, v]["trace"] = HAS_TRACE.NO_TRACE
                    unkown_cells.append(u)
                    unkown_cells.append(v)
                    return True
    return False


show()
while True:
    while derive():
        print(count())
        pass
    show()
    if not prevent_loop():
        break

show()

print(count())
