with open("input.txt", "r") as file:
	data = file.read().replace("[","").replace("]","").split(" ")

def apply_instr(current, instr):
	str_current = str(current)
	if instr == "bksp":
		res = 0 if len(str_current) == 1 else int(str_current[:-1])
	elif instr == "oct":
		octal = "0" if current == 0 else ""
		_current = current
		while _current > 0:
			octal = f"{_current % 8}{octal}"
			_current = _current // 8
		res = int(octal)
	elif "->" in instr:
		spl = instr.split("->")
		res = int(str_current.replace(spl[0], spl[1]))
	elif "/" in instr:
		res = current // int(instr[1:])
	elif "*" in instr:
		res = current * int(instr[1:])
	else:
		res = int(instr) if current == 0 else int(f"{current}{instr}")
	return res if res < 10_000 else current

seen = {0}
cands = {0}
while True:
	updates = set()
	for c in cands:
		updates |= set([apply_instr(c, i) for i in data])
	new = updates - seen
	if len(new) > 0:
		seen |= new
		cands = new
	else:
		break
print(sum(seen))


