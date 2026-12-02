import sys
from pathlib import Path

day = Path(__file__).stem
file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
lines = (Path(__file__).parent / f"../../AoC-input/2026/{day}/{file}").read_text().splitlines()

# roygbv
program = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

last_char = "r"
distance = 0
for char in lines[0]:
    distance += program[char] - program[last_char]
    if program[char] <= program[last_char]:
        distance += 6
    last_char = char

print("Part 1:", distance)

counts = {
    "r": 1,
    "v": 0,
    "b": 0,
    "g": 0,
    "y": 0,
    "o": 0,
}

for char in lines[0]:
    counts[char] = counts.get(char, 0) + 1

distance = 0
last_char = "r"
for char in counts.items():
    distance += max((char[1] - 1), 0) * 6
    if char[1] != 0 and char[0] != last_char:
        distance += program[char[0]] - program[last_char] + (0 if last_char == "r" else 6)
        last_char = char[0]

print("Part 2:", distance)
