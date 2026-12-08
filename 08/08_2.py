with open("input_08.txt", "r") as f:
    seed = f.readline().replace("Seed: ", "").strip()
    start = int(f.readline().replace("Password start: ", "").strip())
    length = int(f.readline().replace("Password length: ", "").strip())

orig_seed = seed

start += 100000000000000

# i = 1
# while len(seed) < start + length:
#     suffix = seed[i - 1 : 2 * i - 1]
#     seed += suffix[::-1]
#     i += 1
#     print(seed)

# a = [i + 1 for i, c in enumerate(seed) if c == "a"]
# print(a)
# b = [i + 1 for i, c in enumerate(seed) if c == "b"]
# print(b)
# c = [i + 1 for i, c in enumerate(seed) if c == "c"]
# print(c)
# d = [i + 1 for i, c in enumerate(seed) if c == "d"]
# print(d)
# e = [i + 1 for i, c in enumerate(seed) if c == "e"]
# print(e)


seed = orig_seed

i = 0
l = len(seed)

pos = list(range(start, start + length))

while l < start + length:
    i += 1
    l += i

while i > 0:
    pl = l - i

    for c, p in enumerate(pos):
        if p > pl:
            d = p - pl
            pos[c] = 2 * i - d

    l = pl
    i -= 1

    print(i, pos)


print("".join([seed[i - 1] for i in pos]))
