from pathlib import Path


def read_trees():
    input_path = Path(__file__).with_name('input.txt')
    with open(input_path, 'r') as file:
        grid = [line.strip() for line in file if line.strip()]

    return {(row, col)
            for row, line in enumerate(grid)
            for col, char in enumerate(line)
            if char == '#'}


def count_squares(trees):
    points = list(trees)
    total = 0

    for i, (r1, c1) in enumerate(points):
        for r2, c2 in points[i + 1:]:
            dr = r2 - r1
            dc = c2 - c1

            if (r1 + r2 - dc) % 2 or (c1 + c2 + dr) % 2:
                continue

            r3 = (r1 + r2 - dc) // 2
            c3 = (c1 + c2 + dr) // 2
            r4 = (r1 + r2 + dc) // 2
            c4 = (c1 + c2 - dr) // 2

            if (r3, c3) in trees and (r4, c4) in trees:
                total += 1

    return total // 2


print(count_squares(read_trees()))
