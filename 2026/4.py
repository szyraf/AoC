import sys
from pathlib import Path

day = Path(__file__).stem
file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
lines = (Path(__file__).parent / f"../../AoC-input/2026/{day}/{file}").read_text().splitlines()

def solve(lines):
    min_sum = 0
    for line in lines:
        barcode = []
        question_marks_at_start = 0
        still_start = True
        question_marks_at_end = 0
        for char in line:
            barcode.append(char)
            if char == "?":
                question_marks_at_end += 1
                if still_start:
                    question_marks_at_start += 1
            else:
                still_start = False
                question_marks_at_end = 0

        barcode = barcode[question_marks_at_start:len(barcode) - question_marks_at_end]

        if barcode == []:
            min_sum += 1
            continue

        for candidate_len in range(1, len(barcode) + 1):
            pattern = [None] * candidate_len
            is_valid = True
            for pos in range(len(barcode)):
                if barcode[pos] != "?":
                    if pattern[pos % candidate_len] is None:
                        pattern[pos % candidate_len] = barcode[pos]
                    elif pattern[pos % candidate_len] != barcode[pos]:
                        is_valid = False
                        break
            if is_valid:
                min_sum += candidate_len
                break
    return min_sum


print("Part 1:", solve(lines))
print("Part 2:", solve(["".join(lines)]))
