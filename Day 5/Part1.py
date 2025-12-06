with open("Day 5/input.txt", "r", encoding="utf-8") as f:
    input = f.read().splitlines()

idx = input.index("")
ranges = input[:idx]
ingredients = input[idx+1:]
fresh = []
count = 0
for range in ranges:
    temp = range.split("-")
    first, last = int(temp[0]), int(temp[1])
    delete = []
    for ingredient in ingredients:
        if first <= int(ingredient) and last >= int(ingredient):
            fresh.append(ingredient)
            count += 1
            delete.append(ingredient)
    for x in delete:
        ingredients.remove(x)

print(count)