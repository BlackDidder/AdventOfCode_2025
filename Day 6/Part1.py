with open("input.txt", "r", encoding="utf-8") as f:
    input = f.read().splitlines()

zeilen = [z.split() for z in input]
spalten = [list(s) for s in zip(*zeilen)]
result = 0

for spalte in spalten:
    current = 0
    match spalte[len(spalte) - 1]:
        case "+":
            for z in spalte[:-1]:
                current += int(z)
        case "*":
            current = 1
            for z in spalte[:-1]:
                current *= int(z)
    result += current

print(result)