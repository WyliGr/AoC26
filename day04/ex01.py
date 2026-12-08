from pathlib import Path


def read_barcodes():
    input_path = Path(__file__).with_name('input.txt')
    with open(input_path, 'r') as file:
        return [line.strip() for line in file if line.strip()]


def smallest_pattern(barcode):
    for size in range(1, len(barcode) + 1):
        seen = {}
        for index, char in enumerate(barcode):
            if char == '?':
                continue
            slot = index % size
            if seen.setdefault(slot, char) != char:
                break
        else:
            return size

    return len(barcode)


barcodes = read_barcodes()
print(sum(smallest_pattern(barcode) for barcode in barcodes))
