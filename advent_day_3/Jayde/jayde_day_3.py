from pathlib import Path
import numpy as np

TREE_GRID_FILENAME = "grid.txt"

def main():
    tree_file = Path(__file__).resolve().parent / TREE_GRID_FILENAME
    py_rows = []
    # collect matrix into python nested list garbage, convert to binary, then collect into a numpy array
    with open(tree_file, 'r', encoding="utf-8") as file:
        for line in file:
            row = [1 if char == "#" else 0 for char in line.strip()]
            py_rows.append(row)

    matrix = np.array(py_rows)

    # bitmask or Galois Field order 2. GF gives an even count when all four corners are multiplied (a * b * c * d = 1).
    # Any candidate for a square will be a 1. Then the difference between the row indices will be required top/bottom distance to reach a square.

    # Nested loops sucks. Instead, I can take the same idea and shift towards the corner instead. Element-wise multiplication will stack all of the
    # matrices on top of each other, and I can
    size, _ = matrix.shape
    limit = size - 1
    accumulator = 0
    # Same index + dimension idea, but doing the whole matrix for every possible square size.
    for dimension in range(1, limit):
        top_left = matrix[:-dimension, :-dimension]
        top_right = matrix[:-dimension, dimension:]
        bottom_left = matrix[dimension:, :-dimension]
        bottom_right = matrix[dimension:, dimension:]

        # once all matrices are on top of each other, & will give all matrices of the candidate size
        squares = top_left & top_right & bottom_left & bottom_right
        count = np.count_nonzero(squares)
        print(f"found {count} squares of {dimension}x{dimension} dimension")
        accumulator += count

    print(f"found {accumulator} total squares")

if __name__ == "__main__":
    main()