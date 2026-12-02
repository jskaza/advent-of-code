with open("input.txt", "r") as f:
    data = list(f.read())

order = {k: v for v,k in enumerate(list("roygbv"))}
current = "r"
steps = 0

def update_distance(a, b, order):
    update = order[b] - order[a]
    return update if update > 0 else len(order) + update

while len(data) > 0:
    options = set(data)
    max_option = (None, 0)
    for o in options:
        u = update_distance(current, o, order)
        if u > max_option[1]:
            max_option = (o, u)
    current = max_option[0]
    steps += max_option[1]
    data.remove(max_option[0])

print(steps)
    
         
