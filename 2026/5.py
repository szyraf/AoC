import sys
from pathlib import Path

day = Path(__file__).stem
file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
lines = (Path(__file__).parent / f"../../AoC-input/2026/{day}/{file}").read_text().splitlines()

def operation(number, button):
    button = button[1:-1]

    if button == "oct":
        number = int(format(number, "o"))
    elif button == "bksp":
        if number <= 9:
            number = 0
        else:
            number = int(str(number)[:-1])
    elif button[0] == "*":
        number *= int(button[1:])
    elif button[0] == "/":
        number //= int(button[1:])
    elif "->" in button:
        number = str(number)
        number2 = ""
        for char in number:
            if char == button.split("->")[0]:
                number2 += button.split("->")[1]
            else:
                number2 += char
        number = int(number2)
    else:
        number = str(number)
        number += button
        number = int(number)

    return number

buttons = lines[0].split(" ")
possibilities = {0}
for i in range(len(buttons)):
    for j in range(len(buttons)):
        for k in range(len(buttons)):
            number = operation(0, buttons[i])
            possibilities.add(number)
            number = operation(number, buttons[j])
            possibilities.add(number)
            number = operation(number, buttons[k])
            possibilities.add(number)

print("Part 1:", sum(possibilities))

possibilities = {0}
new_possibilities = {0}
while new_possibilities:
    for p in new_possibilities:
        possibilities.add(p)

    for start in new_possibilities.copy():
        for i in range(len(buttons)):
            new_number = operation(start, buttons[i])
            if new_number <= 9999:
                new_possibilities.add(new_number)
    
    new_possibilities -= possibilities

print("Part 2:", sum(possibilities))
