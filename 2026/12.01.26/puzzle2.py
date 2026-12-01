from collections import Counter
from math import prod

with open("input.txt", "r", encoding="utf-8") as file:
	ids = [int(line.rstrip("\n")) for line in file.readlines()]

counts = Counter(ids)

print(prod([x[0] for x in counts.most_common()[-3:]]))