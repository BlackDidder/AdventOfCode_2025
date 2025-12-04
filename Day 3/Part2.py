import numpy as np
from typing import List

with open("Day 3/input.txt", "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

result = 0

for line in lines:
    digits = [int(d) for d in line]
    batteries_idx: List[int] = []
    current_idx = 0
    
    n = len(digits)
    for remaining in range(12, 0, -1):
        max_search_idx = n - remaining + 1
        max_idx = np.argmax(digits[current_idx:max_search_idx])
        batteries_idx.append(current_idx + max_idx)
        current_idx += max_idx + 1

    current = int("".join(str(digits[i]) for i in batteries_idx))
    result += current

print(result)