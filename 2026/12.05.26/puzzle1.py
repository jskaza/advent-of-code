from itertools import product

with open("input.txt", "r") as file:
	data = file.read().replace("[","").replace("]","").split(" ")

perms = list(product(data, repeat=3))

def apply_instr(current, instr):
	str_current = str(current)
	if instr == "bksp":
		return 0 if len(str_current) == 1 else int(str_current[:-1])
	elif instr == "oct":
		octal = "0" if current == 0 else ""
		while current > 0:
			octal = f"{current % 8}{octal}"
			current = current // 8
		return int(octal)
	elif "->" in instr:
		spl = instr.split("->")
		return int(str_current.replace(spl[0], spl[1]))
	elif "/" in instr:
		return current // int(instr[1:])
	elif "*" in instr:
		return current * int(instr[1:])
	else:
		return int(instr) if current == 0 else int(f"{current}{instr}")

vals = set()
for p in perms:
	val = 0
	for i in p:
		val = apply_instr(val, i)
	vals.add(val)

print(sum(vals))