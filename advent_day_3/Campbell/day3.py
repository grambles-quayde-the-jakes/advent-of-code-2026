# Advent of Code, day 3.
# Campbell('s teeth hurt a lot)

from collections import defaultdict
from dataclasses import dataclass
from itertools import permutations
from pathlib import Path

# Looking at sets of sets of tuples of ints was giving me a headache.
@dataclass(frozen=True)
class Tree:
    r: int
    c: int

@dataclass(frozen=True)
class Square:
    trees: frozenset[Tree]

def main():

    # PART 1: Matrices are inventions of the Devil for the purpose of tempting me to drink.

    ''' 
    Step 1: Record coords of every tree in a set.
    ''' 
    script_dir = Path(__file__).resolve().parent

    trees: set[Tree] = set()

    with open(f"{script_dir}/input", "r") as f:
        row_num = 0
        for ln in f:
            row = ln.rstrip("\n")
            trees.update ([Tree(row_num, i) for i, x in enumerate(row) if x == "#"])
            row_num += 1

    ''' 
    Step 2: Find every combination of two trees on the same row,
            find distance between them, extrapolate potential 3rd and 4th trees,
            check if tree exists.
    '''

    p1_squares: set[Square] = set()

    # load all this upfront, bc we run in On^2 otherwise.
    # unnecessary for this small of an input set, but good practice
    by_row: defaultdict[int, set[Tree]] = defaultdict(set)
    for t in trees:
        by_row[t.r].add(t)
            
    for this_tree in trees:
        for rightward_buddy in [adj_buddy for adj_buddy in by_row[this_tree.r] if adj_buddy.c > this_tree.c]:
            # For every tree to the right of the one we're looking at:
            diff: int = rightward_buddy.c - this_tree.c
            # Generate new cords for below and diagonal, and see if trees exist there.
            below_buddy = Tree(this_tree.r + diff, this_tree.c)
            distant_buddy = Tree(this_tree.r + diff, this_tree.c + diff)
            if below_buddy in trees and distant_buddy in trees:
                #Square exists, add it to the set of squares.
                p1_squares.add(Square(frozenset([this_tree, rightward_buddy, below_buddy, distant_buddy])))
    print(f"Part 1 solution (number of squares): {len(p1_squares)}")

    # PART 2: Squares can now be rhombuses.
    
    '''
    Step 1: Find the relation between ANY 2 trees, and then generate two coords from that.
    eg. squares at [0, 1] and [1, 4] (+1row, +3col)
    projected trees are [4, 3] (+3row, -1col) and [3, 0] (-1row, -3col)
    Sooo~, take relation between any 2 squares (a, b), the next 2 are generated via:
    (b, -a), (-a, -b)
    '''
    p2_squares: set[Square] = set()

    for a, b in permutations(trees, 2): # looks like we're running in On^2 anyway
        # Find the relationship between these two trees.
        delta_r = b.r - a.r
        delta_c = b.c - a.c
        # Extrapolate the necessary trees to make a square.
        third_tree = Tree(b.r + delta_c, b.c - delta_r)
        fourth_tree = Tree(third_tree.r - delta_r, third_tree.c - delta_c)
        # Do these theoretical trees exist?
        if third_tree in trees and fourth_tree in trees:
            p2_squares.add(Square(frozenset([a, b, third_tree, fourth_tree])))
    print(f"Part 2 solution (number of squares): {len(p2_squares)}")

if __name__ == "__main__":
    main()