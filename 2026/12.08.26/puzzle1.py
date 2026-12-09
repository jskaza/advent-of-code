with open("input.txt", "r", encoding="utf-8") as file:
	data = [line.rstrip("\n") for line in file.readlines()]

seed = data[0].split(" ")[-1]
start = int(data[1].split(" ")[-1])
length = int(data[2].split(" ")[-1])

password = seed
ct = 0
while len(password) < (start + length):
	password = f"{password}{"".join(reversed(password[ct:ct+ct+1]))}"
	ct+=1
print(password[start-1:start+length-1])