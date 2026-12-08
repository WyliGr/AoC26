from pathlib import Path


def smallest_pattern(barcode):
    known = [(index, char)
             for index, char in enumerate(barcode)
             if char != '?']

    for size in range(1, len(barcode) + 1):
        seen = {}
        for index, char in known:
            slot = index % size
            if seen.setdefault(slot, char) != char:
                break
        else:
            return size

    return len(barcode)


input_path = Path(__file__).with_name('input.txt')
with open(input_path, 'r') as file:
    barcode = ''.join(line.strip() for line in file)

print(smallest_pattern(barcode))
