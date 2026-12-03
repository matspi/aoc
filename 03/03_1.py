trees = set()

with open("input_03.txt", "r") as f:
    for r, l in enumerate(f.readlines()):
        for c, s in enumerate(l.strip()):
            if s == "#":
                trees.add((r, c))


by_row = sorted(trees, key=lambda x: x[0])
count = 0
for row in by_row:
    same_row = set([t for t in trees if t[0] == row[0] and t[1] > row[1]])
    for right_tree in same_row:
        dist = right_tree[1] - row[1]
        if (row[0] + dist, row[1]) in trees and (row[0] + dist, row[1] + dist) in trees:
            count += 1

print(count)
