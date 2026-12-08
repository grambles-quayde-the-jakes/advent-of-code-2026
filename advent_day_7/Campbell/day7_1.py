# Advent of Code Day 7
# Campbell (learned about the walrus operator today)

import re

from pathlib import Path

AT_RE      = re.compile(r"(\w+) is at ([+-]?\d+),\s*([+-]?\d+)")
OFFSET_RE  = re.compile(r"(\w+) is ([+-]?\d+),\s*([+-]?\d+) from (\w+)")
BETWEEN_RE = re.compile(r"(\w+) is between (\w+) and (\w+)")

# Some storage for our different kinds of operations.
positions: dict[str, tuple[int, int]] = {}
offsets:   dict[str, dict[str, tuple[int, int]]] = {}
betweens: dict[str, list[tuple[str, str]]] = {}

def sort_line(ln: str) -> None:
    # Sort each line into a bin based on the kind of operation it is.
    if m := AT_RE.fullmatch(ln):
        name, x, y = m.groups()
        positions[name] = (int(x), int(y))
    elif m := OFFSET_RE.fullmatch(ln):
        name, dx, dy, ref = m.groups()
        # Theoretically we can have multiple location refs for the same thing.
        offsets.setdefault(name, {})[ref] = (int(dx), int(dy))
    elif m := BETWEEN_RE.fullmatch(ln):
        name, a, b = m.groups()
        betweens.setdefault(name, []).append((a, b)) # Ditto
    else:
        raise ValueError(f"Unrecognised line: {ln!r}")

def parse_input() -> None:
    script_dir = Path(__file__).resolve().parent
    with open(f"{script_dir}/input", 'r') as f:
        for ln in f:
            ln = ln.strip()

            sort_line(ln)

def resolve_loc(name: str) -> tuple[int, int]:
    # To be called recursively.

    # Base case.
    if name in positions:
        return positions[name]

    # Other case = call resolve_loc() on referenced nodes
    if name in offsets:
        ref, (dx, dy) = next(iter(offsets[name].items()))
        x, y = resolve_loc(ref)
        return (x + dx, y + dy)
    elif name in betweens:
        # get coords back from children
        a, b = betweens[name][0]
        ax, ay = resolve_loc(a)
        bx, by = resolve_loc(b)
        return((ax + bx) // 2, (ay + by) // 2)

    # This should never fire but it's good practice. 0:)
    raise KeyError(f"Something's broke. {name!r}")

def part1():
    # Problem: Find the coordinates of SHOVEL
    print(resolve_loc("SHOVEL"))

def part2():
    # Problem: Find the X
    print(resolve_loc("X"))
        

if __name__ == "__main__":
    parse_input()
    part1()
    part2()