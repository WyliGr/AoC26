from pathlib import Path


def inputToList(chemin):
    input_path = Path(__file__).with_name('input.txt')
    with open(input_path, 'r') as file:
        for line in file:
            for char in line:
                chemin.append(char)
        chemin.pop()

def stockCounter(chemin, stock, loop):
    for char in loop:
        stockChar = chemin.count(char)
        stock.update({char: stockChar})


def move(stock, loop):
    steps = 0
    pos = 0
    total = sum(stock.values())

    for _ in range(total):
        for dist in range(6, 0, -1):
            target_idx = (pos + dist) % 6
            char = loop[target_idx]
            if stock[char] > 0:
                stock[char] -= 1
                steps += dist
                pos = target_idx
                break

    return steps


stock = {}
chemin = []
loop = ["r", "o", "y", "g", "b", "v"]

inputToList(chemin)
stockCounter(chemin, stock, loop)

steps = move(stock, loop)

print(steps)
