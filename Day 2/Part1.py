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
    if not halb: continue
    if len(s)%2: continue
    if int(s[:halb]) == int(s[halb:]): 
        invIDs.append(id)
        result += id

print(result)