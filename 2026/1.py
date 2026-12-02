import sys
from pathlib import Path

day = Path(__file__).stem
file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
lines = (Path(__file__).parent / f"../../AoC-input/2026/{day}/{file}").read_text().splitlines()

counts = {}
for line in lines:
    counts[int(line)] = counts.get(int(line), 0) + 1

most_common = sorted(counts.items(), key=lambda x: x[1])
print("Part 1:", most_common[-3][0] * most_common[-2][0] * most_common[-1][0])
print("Part 2:", most_common[0][0] * most_common[1][0] * most_common[2][0])
