TREE_CHAR = "#"


def find_tree_pairs_horizontal(row: str):
    trees = []

    for i, char in enumerate(row):
        if char == TREE_CHAR:
            trees.append(i)

    tree_pairs = []
    for i, tree_index_one in enumerate(trees):
        for tree_index_two in trees[i + 1 :]:
            tree_pairs.append((tree_index_one, tree_index_two))

    return tree_pairs


def get_row(pairs: list[tuple[int]], level: int) -> tuple[int] | None:
    try:
        return pairs[level]
    except IndexError:
        return None


def main():

    with open("input.txt", "r") as forest_file:
        forest = forest_file.readlines()
        # forest = ["#.#", "...", "#.#"]  # answer is 1

    tree_pairs = [find_tree_pairs_horizontal(row) for row in forest]

    squares = 0
    for y, row in enumerate(tree_pairs):
        for tree_pair in row:
            opener, closer = tree_pair
            distance = closer - opener
            vertical_row = get_row(tree_pairs, y + distance)
            if vertical_row is None:
                continue

            if tree_pair in vertical_row:
                squares += 1

    print(squares)


if __name__ == "__main__":
    main()
