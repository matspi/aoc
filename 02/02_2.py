with open("input_02.txt", "r") as f:
    program = f.read().strip()

dist = [
    ("r", "o", 1),
    ("r", "y", 2),
    ("r", "g", 3),
    ("r", "b", 4),
    ("r", "v", 5),
    ("r", "r", 6),
    ("o", "o", 6),
    ("o", "y", 1),
    ("o", "g", 2),
    ("o", "b", 3),
    ("o", "v", 4),
    ("o", "r", 5),
    ("y", "o", 5),
    ("y", "y", 6),
    ("y", "g", 1),
    ("y", "b", 2),
    ("y", "v", 3),
    ("y", "r", 4),
    ("g", "o", 4),
    ("g", "y", 5),
    ("g", "g", 6),
    ("g", "b", 1),
    ("g", "v", 2),
    ("g", "r", 3),
    ("b", "o", 3),
    ("b", "y", 4),
    ("b", "g", 5),
    ("b", "b", 6),
    ("b", "v", 1),
    ("b", "r", 2),
    ("v", "o", 2),
    ("v", "y", 3),
    ("v", "g", 4),
    ("v", "b", 5),
    ("v", "v", 6),
    ("v", "r", 1),
]


current = "r"
total = 0

while len(program) > 0:
    possible = [e for e in dist if e[0] == current and e[1] in program]
    s = sorted(possible, key=lambda x: x[2], reverse=True)
    c = s[0]

    total += c[2]
    current = c[1]

    idx = program.index(current)
    program = "".join(char for i, char in enumerate(program) if i != idx)

    pass

print(total)
