with open("input.txt", "r") as f:
    data = list(f.read())

order = {k: v for v,k in enumerate(list("roygbv"))}
current = "r"
steps = 0

for d in data:
    update = order[d] - order[current]
    steps += update if update > 0 else len(order) + update
    current = d

print(steps)
    
