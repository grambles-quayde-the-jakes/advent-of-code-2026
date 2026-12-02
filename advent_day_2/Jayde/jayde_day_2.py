from pathlib import Path

COLOR_PATH_FILENAME = "path.txt"

def main():
    # probably mod?
    # I didn't read properly and added an extra indigo color :']
    #modulo = 7
    modulo = 6
    aggregate = 0
    robot_position = 'r'
    path_file = Path(__file__).resolve().parent / COLOR_PATH_FILENAME
    # going to try just adding base 7
    color_map = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        #'i': 5,
        #'v': 6,
        'v': 5,
    }
    path = Path(path_file).read_text(encoding="utf-8")
    for color in path:
        if color not in color_map:
            continue
        print(f"Robot is currently at position {robot_position}")

        print(f"roboto got {color}")

        # forgot parentheses; you know, like a fool
        # shifting by 1 and then shifting back so that 0 maps back to 7
        next_move = (color_map[color] - color_map[robot_position] - 1) % modulo + 1

        print(f"need to move {next_move}")
        aggregate += next_move
        print(f"roboto has moved total {aggregate}")
        robot_position = color


if __name__ == "__main__":
    main()