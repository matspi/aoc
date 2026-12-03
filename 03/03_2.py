trees = set()

with open("input_03.txt", "r") as f:
    for r, l in enumerate(f.readlines()):
        for c, s in enumerate(l.strip()):
            if s == "#":
                trees.add((r, c))


by_row = sorted(trees, key=lambda x: x[0])
count = 0
found = set()
for r1, c1 in trees:
    for r2, c2 in trees:
        if r1 == r2 and c1 == c2:
            continue

        dr = r2 - r1
        dc = c2 - c1

        if (r1 + dc, c1 - dr) in trees and (r2 + dc, c2 - dr) in trees:
            square = frozenset(
                ((r1, c1), (r2, c2), (r1 + dc, c1 - dr), (r2 + dc, c2 - dr))
            )
            if square in found:
                continue
            found.add(square)
            count += 1

print(count)
