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

    print(f"axis-aligned search found {accumulator} total squares")

    # Part 2; if axis-aligned squares are a specific case. A general case should allow for rotated squares.
    # if r, c = row, column; dimension is just delta r and delta c. Squares are found at r + delta r, c + delta c.
    # For part 1 | delta r = 0 and delta c = dimension, (0, 0), (0, dimension), (dimension, 0), and (dimension, dimension)

    accumulator = 0
    # this skips all axis-aligned squares
    #for r in range(1, limit):
    for r in range(0, limit):
        # this skips a bunch of squares
        #for c in range(1, limit):
        for c in range(1, size - r):
            count = find_squares(matrix, r, c)
            print(f"found {count} sqaures of {r}x{c} dimension")
            accumulator += count

    print(f"generalized search found {accumulator} total squares")

def find_squares(matrix: np.ndarray, delta_r: int, delta_c: int) -> int:
    # floating points don't work for indexing
    # rotate = lambda r, c, theta: np.array([[np.cos(theta), -np.sin(theta)], [np.sin(theta), np.cos(theta)]]) @ [r, c]
    # simplified where theta = 90 deg and theta = -90 deg
    rotate_clockwise = lambda r, c: np.array([[0, 1], [-1, 0]]) @ [r, c]
    rotate_counterclockwise = lambda r, c: np.array([[0, -1], [1, 0]]) @ [r, c]

    box_span = delta_r + delta_c
    height = len(matrix) - box_span
    width = len(matrix[0]) - box_span

    # basing the index off of point one doesn't work with diagonals because it's not guaranteed to be the left-most point
    # I'm getting too deep in the weeds with this. I think I can just treat it like a bounding box
    r0, c0 = 0, delta_r
    def transform_matrix(row_offset: int, column_offset: int) -> np.ndarray:
        row_start = r0 + row_offset
        column_start = c0 + column_offset
        return matrix[row_start:row_start + height, column_start:column_start + width]

    p1_row_offset, p1_column_offset = 0, 0
    point_one = transform_matrix(p1_row_offset, p1_column_offset)

    p2_row_offset, p2_column_offset = delta_r, delta_c
    point_two = transform_matrix(p2_row_offset, p2_column_offset)

    p3_row_offset, p3_column_offset = rotate_clockwise(delta_r, delta_c)
    point_three = transform_matrix(p3_row_offset, p3_column_offset)

    # point 4 is just a combination of the offsets of points 2 and 3
    p4_row_offset = p2_row_offset + p3_row_offset
    p4_column_offset = p2_column_offset + p3_column_offset
    point_four = transform_matrix(p4_row_offset, p4_column_offset)


    # once all matrices are on top of each other, & will give all matrices of the candidate size
    squares = point_one & point_two & point_three & point_four
    count = np.count_nonzero(squares)
    return int(count)

if __name__ == "__main__":
    main()