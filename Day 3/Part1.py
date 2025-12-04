with open("Day 3/input.txt", "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

result = 0

for line in lines:
    current = 0
    digits = list(line)
    current = max(int(digits[i] + digits[j])
                  for i in range(len(digits))
                  for j in range(i+1, len(digits)))
    result += current

print (result)