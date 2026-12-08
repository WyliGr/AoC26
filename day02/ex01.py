from pathlib import Path


def inputToList(chemin):
    input_path = Path(__file__).with_name('input.txt')
    with open(input_path, 'r') as file:
        for line in file:
            for char in line:
                chemin.append(char)
        chemin.pop()

def move(chemin, pos):
    steps = 0
    index = loop.index(pos)

    for instruction in chemin:
        if instruction not in loop:
            continue

        if pos != instruction:
            while pos != instruction:
                steps = steps + 1
                index = index + 1
                pos = loop[index % len(loop)]
        else:
            steps = steps + 6

    return steps


chemin = []
loop = ["r", "y", "o", "g", "b", "v"]
pos = "r"

inputToList(chemin)
steps = move(chemin, pos)
print(steps)
