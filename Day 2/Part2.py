def check_equal_parts(num, parts):
    s = str(num)
    if len(s) % parts: return False
    part_len = len(s) // parts
    teile = [s[i*part_len:(i+1)*part_len] for i in range(parts)]
    return all(t == teile[0] for t in teile)

with open("Day 2/input.txt", "r", encoding="utf-8") as f:
    line = f.read().split(",")

ids = []
invIDs = []
result = 0

for x in line:
    area = list(map(int, x.split("-")))
    current = area[0]
    while current < area[1]:
        ids.append(current)
        current += 1

for id in ids:
    s = str(id)
    halb = len(s) // 2
    if not id: continue
    for i in range(2, len(str(id))+1):
        if check_equal_parts(id, i): 
            result += id
            invIDs.append(id)
            break

print(result)