import sys
from pathlib import Path

day = Path(__file__).stem
file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
lines = (Path(__file__).parent / f"../../AoC-input/2026/{day}/{file}").read_text().splitlines()

grid = arr = [[None] * len(lines[0]) for _ in range(len(lines[0]))]
for i, line in enumerate(lines):
    for j, char in enumerate(line):
        grid[i][j] = char == "#"

squares = 0
for y in range(len(grid[0])):
    for x in range(len(grid[0])):
        if grid[y][x]:
            for x2 in range(x + 1, len(grid[0])):
                if (y + x2 - x) < len(grid[0]) and grid[y][x2] and grid[y + x2 - x][x] and grid[y + x2 - x][x2]:
                    squares += 1

print("Part 1:", squares)

squares = 0
for y in range(len(grid[0])):
    for x in range(len(grid[0])):
        if grid[y][x]:
            for x2 in range(x + 1, len(grid[0])):
                for y2 in range (y, len(grid[0])):
                    if (y + x2 - x) < len(grid[0]) and (x - (y2 - y)) >= 0 and (y2 + x2 - x) < len(grid[0]) and (x2 - (y2 - y)) >= 0 and grid[y2][x2] and grid[y + x2 - x][x - (y2 - y)] and grid[y2 + x2 - x][x2 - (y2 - y)]:
                            squares += 1

print("Part 2:", squares)
