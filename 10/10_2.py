import networkx as nx
from math import prod

with open("input_10.txt", "r") as f:
    content = f.read()

total = []


def check(rs, s):
    for r in rs:
        found = True
        for p in r:
            if p not in s:
                found = False
                break
        if found:
            return True
    return False


def show(G, rob, shelt, x, y):
    for pos in rob:
        for r in range(x + 1):
            row = ""
            for c in range(y + 1):
                if (r, c) not in G:
                    row += "#"
                elif (r, c) in pos:
                    row += "@"
                elif (r, c) in shelt:
                    row += "S"
                else:
                    row += "."
            print(row)
        print()
    print()
    print()


for block in content.split("\n\n"):
    G = nx.Graph()
    robots = []
    shelters = []

    num_lines = 0
    num_columns = 0
    for r, l in enumerate(block.split("\n")):
        for c, t in enumerate(l.strip()):
            if t != "#":
                G.add_node((r, c))

                if (r - 1, c) in G:
                    G.add_edge((r, c), (r - 1, c))
                if (r, c - 1) in G:
                    G.add_edge((r, c), (r, c - 1))

            if t == "@":
                robots.append((r, c))
            if t == "S":
                shelters.append((r, c))

            num_columns = c
        num_lines = r

    steps = 0
    rob_pos = tuple(robots)
    possible_rob_pos = {rob_pos}
    seen = {rob_pos}

    show(G, possible_rob_pos, shelters, num_lines, num_columns)

    dist = nx.multi_source_dijkstra_path_length(G, shelters)
    start = tuple(robots)
    shortest = max(dist[p] for p in start)

    while True:
        steps = 0
        possible_rob_pos = {start}
        seen = {start}
        found = False
        while possible_rob_pos and not found:
            new_possible = set()
            for pos in possible_rob_pos:
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    new_pos = []
                    for r in pos:
                        x, y = r
                        if (x + dx, y + dy) in G:
                            r = (x + dx, y + dy)
                        else:
                            r = (x, y)
                        new_pos.append(r)
                    new_pos = tuple(new_pos)
                    if new_pos in seen:
                        continue
                    seen.add(new_pos)
                    shortest_remaining = max(dist[p] for p in new_pos)
                    if steps + shortest_remaining + 1 > shortest:
                        continue
                    new_possible.add(new_pos)

            possible_rob_pos = new_possible
            steps += 1
            found = check(possible_rob_pos, shelters)

            # print(steps, shortest, len(possible_rob_pos))
        if found:
            show(G, possible_rob_pos, shelters, num_lines, num_columns)
            break
        shortest += 1

        pass

    print(steps)
    total.append(steps)
print(prod(total))
