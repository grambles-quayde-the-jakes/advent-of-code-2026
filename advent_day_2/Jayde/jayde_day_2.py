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
        next_move = compute_circular_ring(color_map[color], color_map[robot_position], modulo)

        print(f"need to move {next_move}")
        aggregate += next_move
        print(f"roboto has moved total {aggregate}")
        robot_position = color

    # graph problem? Wrong
    # This is a greedoid (ordered sequence where weight is entirely determined by the previous element) with circular metric properties (ring)
    # So greedy solution = optimal solution
    color_count = {}
    robot_position = 'r'
    aggregate = 0
    # count total occurrences of each color
    for color in path:
        if color not in color_map:
            continue
        color_count[color] = color_count.get(color, 0) + 1
    # compute once before loop runs; nevermind. ThisSucks(): remove from loop and outside of loop and instead define in the while condition
    # with the walrus operator
    #remaining_colors = [c for c, count in color_count.items() if count > 0]

    #create a list of colors that still have counts; if color has no count, it is not produced in the list
    while remaining_colors := [c for c, count in color_count.items() if count > 0]:
        # See 'ThisSucks' above ^
        #remaining_colors = [c for c, count in color_count.items() if count > 0]

        # since greedy solution = optimal solution, whichever color results in the highest distance right now is optimal
        #optimal_color = max(color_map, key=lambda c: compute_circular_ring(color_map[c], color_map[robot_position], modulo))
        # oops. Forgot to pass color map
        optimal_color = max(remaining_colors, key=lambda c: compute_circular_ring(color_map[c], color_map[robot_position], modulo))
        print(f"Optimal next color is {optimal_color}")

        color_count[optimal_color] -= 1
        if color_count[optimal_color] == 0:
            print(f"No more of color {optimal_color} remaining")
            # maybe this isn't necessary since remaining_colors already has a condition
            del color_count[optimal_color]

        #next_move = color_map[optimal_color]
        # need to compute move along ring instead of just the color value
        next_move = compute_circular_ring(color_map[optimal_color], color_map[robot_position], modulo)
        print(f"Roboto moving {next_move} places.")
        aggregate += next_move
        print(f"roboto has moved total {aggregate}")
        robot_position = optimal_color



# separating weight matrix into a function
def compute_circular_ring(u: int, v: int, modulo: int) -> int:
    return (u - v - 1) % modulo + 1

if __name__ == "__main__":
    main()