import re
import itertools
import math

with open("input.txt", "r") as file:
	data = [line.rstrip("\n").replace("?",".") for line in file.readlines()]

def check(seq): 
	unique_letters = set([l for l in seq if l != "."])
	if len(unique_letters) < 2:
		return 1
	else:
		l = 2
		while l <= len(seq):
			rep = math.ceil(len(seq)/l)
			perms = ["".join(x)*rep for x in list(itertools.product(unique_letters, repeat=l))]
			for perm in perms:
				if re.search(seq, perm):
					return l
			l += 1
	return l

print(sum([check(x) for x in data]))