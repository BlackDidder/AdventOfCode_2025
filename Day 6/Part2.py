with open("input.txt", "r", encoding="utf-8") as f:
    input = f.read().splitlines()

zeilen = [list(z) for z in input]
spalten = [list(s) for s in zip(*zeilen)]
result = 0
xmath = True
current = None
for spalte in spalten:
    if spalte[len(spalte) - 1] == "+":
        xmath = True
        current = 0
    elif spalte[len(spalte) - 1] == "*":
        xmath = False
        current = 1
    match xmath:
        case True:
            t = "0"
            for z in spalte[:-1]:
                if not z.isspace():
                    t += z
            current += int(t)
        case False:
            t = "0"
            for z in spalte[:-1]:
                if not z.isspace():
                    t += z
            if int(t) != 0:
                current *= int(t)
    if all(z.isspace() for z in spalte):
        result += current
        current = None
        continue

    if spalte[len(spalte) - 1] == "f":
        result += current

print(result)
