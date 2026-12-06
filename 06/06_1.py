import networkx as nx

G = nx.Graph()

with open("input_06.txt", "r") as f:
    for l in f.readlines():
        f, t = l.strip().split("-")

        for to in t.strip().split(","):
            G.add_edge(f, to.strip())

print(G)
print(nx.center(G))
