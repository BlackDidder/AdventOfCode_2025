with open("Day 1/input.txt", "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

temp = 50
ergebnis = 0

for line in lines:
    richtung = line[0]
    zahl = int(line[1:])

    if richtung == "L":
        temp -= zahl
    elif richtung == "R":
        temp += zahl

    while temp < 0:
        temp += 100

    while temp > 99:
        temp -= 100

    if temp == 0:
        ergebnis += 1

print("Ergebnis:", ergebnis)