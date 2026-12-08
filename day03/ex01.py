from pathlib import Path


def read_grid():
    input_path = Path(__file__).with_name('input.txt')
    with open(input_path, 'r') as file:
        return [line.strip() for line in file if line.strip()]


def count_squares(grid):
    height = len(grid)
    width = len(grid[0])
    total = 0

    for row in range(height):
        for col in range(width):
            if grid[row][col] != '#':
                continue

            max_size = min(height - 1 - row, width - 1 - col)
            for size in range(1, max_size + 1):
                if (grid[row][col + size] == '#' and
                        grid[row + size][col] == '#' and
                        grid[row + size][col + size] == '#'):
                    total += 1

    return total


grid = read_grid()
print(count_squares(grid))
