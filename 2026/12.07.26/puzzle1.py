with open("input.txt", "r", encoding="utf-8") as file:
	data = [line.rstrip("\n") for line in file.readlines()]

def loc(instr, data):
	if "at" in instr:
		return tuple(int(x) for x in instr.split("at ")[-1].split(","))
	elif "from" in instr:
		ref = [x for x in data if x.split(" ")[0] == instr.split("from ")[-1]][0]
		rel = tuple(int(x[1:])*(-1 if x[0] == "-" else 1) for x in instr.split(" ")[2].split(","))
		update = loc(ref, data)
		return (update[0] + rel[0], update[1] + rel[1])
	elif "between" in instr:
		parse = instr.split("between ")[-1].split(" ")
		ref_1 = parse[0]
		ref_1 = [x for x in data if x.split(" ")[0] == ref_1][0]
		ref_2 = parse[-1]
		ref_2 = [x for x in data if x.split(" ")[0] == ref_2][0]
		l1 = loc(ref_1, data)
		l2 = loc(ref_2, data)
		return ((l1[0] + l2[0])//2, (l1[1] + l2[1])//2)

line = [x for x in data if "SHOVEL" in x]
print(",".join([str(x) for x in loc(line[0], data)]))
