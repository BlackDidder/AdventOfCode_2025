with open("Day 1/input.txt", "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

temp = 50
ergebnis = 0

for line in lines:
    richtung = line[0]
    zahl = int(line[1:])

    for _ in range(zahl):
        temp = (temp + (-1 if richtung == 'L' else 1)) % 100
        ergebnis += (temp == 0)

print(ergebnis)