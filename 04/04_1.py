with open("input_04.txt", "r") as f:
    codes = [c.strip() for c in f.readlines()]


def instrs(code):
    for length in range(1, len(code)):
        pattern = ["?"] * length
        i = 0
        match = True
        for c in code:
            if c != "?":
                if pattern[i] == "?":
                    pattern[i] = c
                elif pattern[i] != c:
                    match = False
                    break
            i += 1
            if i >= length:
                i = 0
        if match:
            return length
    return len(code)


ans = 0
for c in codes:
    ans += instrs(c)

print(ans)
