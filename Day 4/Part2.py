with open("Day 4/input.txt", "r", encoding="utf-8") as f:
    input = f.read()

grid = [list(line) for line in input.splitlines()]
rows = len(grid)
cols = len(grid[0])
current = 0
amount = 1
removed = 0
while amount:
    amount = 0
    for row in range(rows):
        for cell in range(cols):
            if grid[row][cell] == '@':
                if row > 0:
                    if cell > 0: 
                        if grid[row - 1][cell - 1] == '@': current +=1
                    if grid[row - 1][cell] == '@': current +=1
                    if cell < cols-1: 
                        if grid[row - 1][cell + 1] == '@': current +=1
                if cell > 0: 
                    if grid[row][cell - 1] == '@': current +=1
                if cell < cols-1: 
                    if grid[row][cell + 1] == '@': current +=1
                if row < rows-1:
                    if cell > 0: 
                        if grid[row + 1][cell - 1] == '@': current +=1
                    if grid[row + 1][cell] == '@': current +=1
                    if cell < cols-1: 
                        if grid[row + 1][cell + 1] == '@': current +=1
                if current < 4: 
                    amount +=1
                    grid[row][cell] = '.'
                current = 0
    removed += amount

print(removed)