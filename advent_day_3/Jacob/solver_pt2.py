TREE_CHAR = "#"


def main():

    with open("input.txt", "r") as forest_file:
        forest = forest_file.readlines()
        # forest = ["#.#", "...", "#.#"]  # answer is 1

    squares = 0
    # find all trees
    all_trees: list[tuple[int, int]] = []
    for ii, row in enumerate(forest):
        for jj, char in enumerate(row):
            if char == TREE_CHAR:
                all_trees.append((jj, ii))

    for first_point in all_trees:
        x1, y1 = first_point
        for second_point in all_trees:
            if first_point == second_point:
                continue
            x2, y2 = second_point
            # get the mid points
            mx = (x1 + x2) / 2
            my = (y1 + y2) / 2

            dx = (x2 - x1) / 2
            dy = (y2 - y1) / 2

            # find our candidates for the other corners
            c3 = (mx - dy, my + dx)
            c4 = (mx + dy, my - dx)

            if c3 in all_trees and c4 in all_trees:
                squares += 1

    squares //= 4
    print(f"total squares: {squares}")


if __name__ == "__main__":
    main()
