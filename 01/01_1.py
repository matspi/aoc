from collections import defaultdict
from math import prod

count = defaultdict(int)

with open("input_01_1.txt", "r") as input:
    for line in input.readlines():
        d = int(line.strip())
        count[d] += 1


print(prod(sorted(count.keys(), key=count.get)[-3:]))
print(prod(sorted(count.keys(), key=count.get)[:3]))
pass
