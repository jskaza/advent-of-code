
with open("input.txt", "r") as file:
	data = [line.rstrip("\n") for line in file.readlines()]
	data = "".join(data)

n = len(data)
for i in range(1,len(data)+1):
	stubs = [data[j:j+i] for j in range(0, n, i)]
	stubs[-1] += "?"*(len(stubs[0])-len(stubs[-1]))
	for s1, s2 in zip(stubs, stubs[1:]):
		if not all((_s1 == _s2 or _s1=="?" or _s2 =="?") for _s1,_s2 in zip(s1,s2)):
			break
	else:
		print(i)
		break
		
