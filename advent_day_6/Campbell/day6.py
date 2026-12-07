# Advent of Code Day 6
# Campbell

import math

from collections import defaultdict
from pathlib import Path

'''
Part 1 Rules:
Grid is always a square.
The corners are always the lights with only 2 cnxns.
Edges always have 3.
Our answer is in the larger group that has 4 cnxns.
'''

TRANSFORMS = [
    lambda r, c: ( r,  c), lambda r, c: ( c, -r),
    lambda r, c: (-r, -c), lambda r, c: (-c,  r),   # 4 rotations
    lambda r, c: ( r, -c), lambda r, c: (-r,  c),
    lambda r, c: ( c,  r), lambda r, c: (-c, -r),   # and their mirrors
]

# Notice how some of these coords do not fit within the 0-41 grid our input makes?
# That's because the grid is actually sub to a larger grid. We need to find the offset along with everything else.
KNOWN_PLACEMENTS = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

PART2_FIND_ME = 2026

def build_graph() -> dict[int, set[int]]:
    # Build graph from input

    graph: dict[int, set[int]] = defaultdict(set)

    script_dir = Path(__file__).resolve().parent
    with open(f"{script_dir}/input", 'r') as f:
        for ln in f:
            splitline = ln.split('-')
            light_id = int(splitline[0])
            cnxns: set[int] = {int(x.rstrip('\n')) for x in splitline[1].split(',')}
            graph[light_id] |= cnxns
            # Backfill inverted connections
            for c in cnxns:
                graph[c].add(light_id)
    return graph

def peel(graph: dict[int, set[int]]) -> dict[int, set[int]]:
    # "Peels" the outer layer of the grid off. Like an onion. Or an ogre.

    new_graph: dict[int, set[int]] = defaultdict(set)

    edge_nodes: set[int] = { k for k, v in graph.items() if len(v) != 4 }
    for light, cnxns in graph.items():
        if light not in edge_nodes:
            new_graph[light] = { x for x in graph[light] if x not in edge_nodes }

    return new_graph

def part_1():
    # The graph we use to represent the grid lighting.
    graph: dict[int, set[int]] = build_graph()
    
    # Find dimensions of grid (it's a square, so side-len is a single value (sqrt of # nodes))
    side_len = math.isqrt(len(graph))
    
    outer_rings = side_len // 2 # removing this number of outer rings will eventually leave us with one element
    for r in range(outer_rings):
        graph = peel(graph)

    # There should now be only 1 element remaining in the graph.
    center = next(iter(graph))

    return center

def part_2():
    # NOW we build out the actual grid.
    # I hate 2D arrays.
    graph: dict[int, set[int]] = build_graph()
    side_len = math.isqrt(len(graph))
    grid = [[None] * side_len for _ in range(side_len)]

    # Find Corners and edges
    corners: set[int] = {k for k, v in graph.items() if len(v) == 2}
    edges: set[int] = {k for k, v in graph.items() if len(v) == 3}

    # Build grid
    placed: dict[int, tuple[int, int]] = {}  # light id -> (row, col)

    def place_light(light: int, r: int, c: int) -> None:
        # what if two lines of code... were one line of code?
        grid[r][c] = light
        placed[light] = (r, c)

    def subtr_coords(a, b):
        # subtracts coordinates b from a
        return (a[0] - b[0], a[1] - b[1])

    border = corners | edges
    place_light(next(iter(corners)), 0, 0)
    # Fill out the top row of the grid
    for c in range(1, side_len):
        prev = grid[0][c - 1] # Place the light that neighbors the last one.
        nxt = next(n for n in graph[prev] if n in border and n not in placed)
        place_light(nxt, 0, c)

    # Fill the remaining rows
    for r in range(1, side_len):
        for c in range(side_len):
            above = grid[r - 1][c]
            (below,) = [n for n in graph[above] if n not in placed]
            place_light(below, r, c)

    assert len(placed) == len(graph)

    for t in TRANSFORMS:
        p = { i: t(*placed[i]) for i in KNOWN_PLACEMENTS } # Apply transform on our known coords.
        if all((subtr_coords(p[i], p[1]) == subtr_coords(KNOWN_PLACEMENTS[i], KNOWN_PLACEMENTS[1]) for i in KNOWN_PLACEMENTS)):
            # If all relationships between known lights are the same after transformation: (this is the correct )
            # We know this is the correct transformation to use.
            dc, dr = subtr_coords(KNOWN_PLACEMENTS[1], p[1]) #Find grid offset (see ln 24).
            c, r = t(*placed[PART2_FIND_ME]) # Location of the node we want on the normal, non-offset grid.
            return (c + dc, r + dr) # apply offset and return with our answer
    else:
        raise Exception("Something broke: No transformation leads to a valid answer.")

if __name__ == "__main__":
    print(f"Part 1 Solution: {part_1()}")
    print(f"Part 2 Solution: {part_2()}")