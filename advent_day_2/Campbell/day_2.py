# Advent of Code, day 2.
# Campbell (is still on heavy painkillers)

from collections import Counter
from pathlib import Path

class Node:
    def __init__(self, data: str):
        self.data = data
        self.next: Node | None = None

class Sequence():
    # construct a looped linked list (trust the process)
    def __init__(self):
        colours = ['r', 'o', 'y', 'g', 'b', 'v']

        nodes = [Node(c) for c in colours]
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i + 1]
        nodes[-1].next = nodes[0]

        self.head: Node = nodes[0]
        self.ptr: Node = self.head

    def walk_to(self, node: str) -> int:
        # Proceed forward until we reach the desired colour, returning the steps it took.
        steps = 0
        if self.ptr.data == node: # If we are already on the right colour, walk 1 step before continuing.
            self.ptr = self.ptr.next # Because we need the NEXT node with that colour.
            steps += 1
        while self.ptr.data != node:
            self.ptr = self.ptr.next
            steps += 1
        return steps

    def print_current_node(self):
        print(self.ptr.data)

def main():

    # PART 1

    script_dir = Path(__file__).resolve().parent

    with open(f"{script_dir}/input", "r") as f:
        route: str = f.readline().rstrip()

    seq1 = Sequence()
    steps1 = 0

    for char in route:
        steps1 += seq1.walk_to(char)
    
    print(f"Part 1: Total steps taken: {steps1}")

    # PART 2

    # To maximize distance travelled, we need to rearrange the colours.
    # First all the reds up front (6 between).
    # Then when we are out of reds, go the 5 betweens and use all of those, etc.
    
    # sort, starting from red, in reverse order (r -> v -> b -> g -> y -> o)

    seq2 = Sequence()
    steps2 = 0

    route_stops = Counter(route)
    new_order = ['r', 'v', 'b', 'g', 'y', 'o']

    new_route = ""
    for colour in new_order:
        new_route += (colour * route_stops[colour])

    for stop in new_route:
        steps2 += seq2.walk_to(stop)
    print (f"Part 2: Total steps taken: {steps2}")


if __name__ == "__main__":
    main()