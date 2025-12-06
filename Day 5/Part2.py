with open("input.txt", "r", encoding="utf-8") as f:
    input = f.read().splitlines()

ranges = input[:input.index("")]
count = 0
intervals = []
merged = []

for trange in ranges:
    first, last = map(int, trange.split("-"))
    intervals.append((first, last))

intervals.sort()
current_start, current_end = intervals[0]

for start, end in intervals[1:]:
    if start <= current_end:
        current_end = max(current_end, end)
    else:
        merged.append((current_start, current_end))
        current_start, current_end = start, end

merged.append((current_start, current_end))

count = sum(end - start + 1 for start, end in merged)
print(count)