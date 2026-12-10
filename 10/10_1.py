import networkx as nx
from math import prod

with open("input_10.txt", "r") as f:
    content = f.read()

total = []

for block in content.split("\n\n"):
    G = nx.Graph()
    robots = []
    shelters = []
    for r, l in enumerate(block.split("\n")):
        for c, t in enumerate(l.strip()):
            if t != "#":
                G.add_node((r, c), tile=t)

                if (r - 1, c) in G:
                    G.add_edge((r, c), (r - 1, c))
                if (r, c - 1) in G:
                    G.add_edge((r, c), (r, c - 1))

            if t == "@":
                robots.append((r, c))
            if t == "S":
                shelters.append((r, c))

    ans = []

    for rob in robots:
        d = nx.single_source_shortest_path_length(G, rob)
        for s in shelters:
            if s in d:
                ans.append(d[s])
                break

    total.append(sum(ans))

print(prod(total))
