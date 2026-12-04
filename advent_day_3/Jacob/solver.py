# Ok, time to think this out.
# I think that if I encouter a hash, the first thing to do is try to find another
# in the same line. Once I have that, I should grab the distance bewteen them.
# then I have the coordinates of the upper two corners and the height. I can then
# check for a hash at (x1, y1 + length) and at (x2, y2 + length). If there are hashes in
# both places then I have found my square
TREE_CHAR = "#"


def get_char_at_position(field: list[list[str]], x: int, y: int) -> str | None:
    try:
        return field[y][x]
    except IndexError:
        return None


def find_closing_hash(
    field: list[list[str]], hash_x: int, hash_y: int
) -> tuple[int, int] | None:
    remaining_row = field[hash_y][hash_x + 1 :]

    for i, char in enumerate(remaining_row):
        if char == "#":
            return i, hash_y

    return None
