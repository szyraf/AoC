import sys
from pathlib import Path

day = Path(__file__).stem
file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
lines = (Path(__file__).parent / f"../../AoC-input/2026/{day}/{file}").read_text().splitlines()

from collections import defaultdict

graph = defaultdict(set)
repetitions = {}
for line in lines:
    chunks = line.split("-")
    first_number = int(chunks[0])
    numbers = str(chunks[1]).split(",")
    for number in numbers:
        repetitions[int(number)] = repetitions.get(int(number), 0) + 1
        graph[first_number].add(int(number))
        graph[int(number)].add(first_number)
    repetitions[first_number] = repetitions.get(first_number, 0) + len(numbers)

corners = []
walls = []
inside = []

for key, value in repetitions.items():
    if value == 2:
        corners.append(key)
    elif value == 3:
        walls.append(key)
    else:
        inside.append(key)

import math

rows = cols = int(math.sqrt(len(graph)))
grid = [[0 for _ in range(cols)] for _ in range(rows)]

part2 = {}

for row in range(rows):
    for col in range(cols):
        if row == 0 and col == 0:
            number = min(repetitions, key=repetitions.get)
            grid[0][0] = number
            corners.remove(number)
        elif (row == 0 or row == rows - 1) and (col == 0 or col == cols - 1):
            if row == 0:
                for corner in corners:
                    if grid[row][col - 1] in graph[corner]:
                        grid[row][col] = corner
                        corners.remove(corner)
                        break
            else:
                for corner in corners:
                    if grid[row - 1][col] in graph[corner]:
                        grid[row][col] = corner
                        corners.remove(corner)
                        break
        elif (row == 0 or row == rows - 1) and not (col == 0 or col == cols - 1):
            for wall in walls:
                if grid[row][col - 1] in graph[wall]:
                    grid[row][col] = wall
                    walls.remove(wall)
                    break
        elif not (row == 0 or row == rows - 1) and (col == 0 or col == cols - 1):
            for wall in walls:
                if grid[row - 1][col] in graph[wall]:
                    grid[row][col] = wall
                    walls.remove(wall)
                    break
        else:
            for element in inside:
                if grid[row][col - 1] in graph[element] and grid[row - 1][col] in graph[element]:
                    grid[row][col] = element
                    inside.remove(element)
                    break
        
        if grid[row][col] == 1 or grid[row][col] == 2 or grid[row][col] == 3 or grid[row][col] == 2026:
            part2[grid[row][col]] = [row, col]

middle = int(rows / 2)
print("Part 1:", grid[middle][middle])

def p2():
    for k in range(4):
        for i in range(4):
            dx1 = 47 - part2[1][0]
            dy1 = 30 - part2[1][1]
            dx2 = 29 - part2[2][0]
            dy2 = 59 - part2[2][1]
            dx3 = 56 - part2[3][0]
            dy3 = 35 - part2[3][1]

            if dx1 == dx2 == dx3 and dy1 == dy2 == dy3:
                print("Part 2: " + str(part2[2026][0] + dx1) + "," + str(part2[2026][1] + dy1))
                return

            for j in [1, 2, 3, 2026]:
                part2[j][i % 2] = middle * 2 - part2[j][i % 2]

        for j in [1, 2, 3, 2026]:
            pos = 1 if (part2[j][0] < middle and part2[j][1] < middle) or (part2[j][0] > middle and part2[j][1] > middle) else 0
            part2[j][pos] = middle * 2 - part2[j][pos]
            

p2()