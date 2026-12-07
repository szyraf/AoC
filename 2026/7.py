import sys
from pathlib import Path

day = Path(__file__).stem
file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
lines = (Path(__file__).parent / f"../../AoC-input/2026/{day}/{file}").read_text().splitlines()

array = {}
for line in lines:
    left, right = line.split(" is ")

    if "at" in right:
        array[left] = (tuple(map(int, right[3:].split(","))),)
    elif "from" in right:
        coords, point = right.split(" from ")
        array[left] = (point, *map(int, coords.split(",")))
    else: # between
        array[left] = tuple(right[8:].split(" and "))

def solve_point(point):
    sum = [0, 0]
    if len(array[point]) == 1: # at
        sum[0] += array[point][0][0]
        sum[1] += array[point][0][1]
    elif len(array[point]) == 3: # from
        solve = solve_point(array[point][0])
        sum[0] += solve[0] + array[point][1]
        sum[1] += solve[1] + array[point][2]
    else: # between
        p1 = solve_point(array[point][0])
        p2 = solve_point(array[point][1])
        sum[0] += int((p1[0] + p2[0]) / 2)
        sum[1] += int((p1[1] + p2[1]) / 2)

    return sum

solve = solve_point("SHOVEL")
print("Part 1:", str(solve[0]) + "," + str(solve[1]))

# print("Part 2:", 0)
