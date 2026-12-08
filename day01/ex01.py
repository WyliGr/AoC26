from pathlib import Path


def inputToArray(arr):
    input_path = Path(__file__).with_name('input.txt')
    with open(input_path, 'r') as file:
        for line in file:
            le = len("\n")
            line = line[:-le]
            arr.append(line)

def bubbleSort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

def counter(arr, nb, counts):
    while len(arr) != 0:
        nb = 0
        while nb < len(arr) and arr[0] == arr[nb]:
            nb = nb + 1
        counts[arr[0]] = nb
        del arr[:nb]

def highOccurences(counts):
    remaining = counts.copy()
    occ1 = max(remaining, key=remaining.get)
    remaining.pop(occ1)
    occ2 = max(remaining, key=remaining.get)
    remaining.pop(occ2)
    occ3 = max(remaining, key=remaining.get)
    remaining.pop(occ3)
    return occ1, occ2, occ3


arr = []
counts = {}
nb = 0
empty = []

inputToArray(arr)
bubbleSort(arr)
counter(arr, nb, counts)
occ1, occ2, occ3 = highOccurences(counts)

result = int(occ1) * int(occ2) * int(occ3)
print(result)
