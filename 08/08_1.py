with open("input_08.txt", "r") as f:
    seed = f.readline().replace("Seed: ", "").strip()
    start = int(f.readline().replace("Password start: ", "").strip())
    length = int(f.readline().replace("Password length: ", "").strip())

start += 100000000000000

i = 1
while len(seed) < start + length:
    suffix = seed[i - 1 : 2 * i - 1]
    seed += suffix[::-1]
    i += 1

print(seed[start - 1 : start - 1 + length])
