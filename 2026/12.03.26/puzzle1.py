with open("input.txt", "r") as file:
	data = [line.rstrip("\n") for line in file.readlines()]

ct = 0
for row, line in enumerate(data):
	for col, char in enumerate(line):
		if char == ".":
			continue
		else: 
			candidates = [i + 1 for i, x in enumerate(line[col+1:]) if x == "#"]	
			for c in candidates:
				try:
					ct += data[row+c][col] == "#" and data[row+c][col+c] == "#"
				except:
					continue

print(ct)		 
		 