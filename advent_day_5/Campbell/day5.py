# Advent of Code Day 5
# Campbell (has minimized The Sims 4 for this.)

from itertools import product
from pathlib import Path

''' 
Part 1: Sum every number accessible with 1-3 button presses (see input file for buttons).
'''

script_dir = Path(__file__).resolve().parent

with open(f"{script_dir}/input", 'r') as f:
    buttons: list[str] = [b[1:-1] for b in f.readline().rstrip('\n').split()]

def append(curr: int, i: int) -> int:
    # [i]
    if curr == 0:
        return i
    else:
        return int(str(curr) + str(i))

def multiply(curr: int, fac: int) -> int:
    # [*i]
    return curr * fac

def divide(curr: int, den: int) -> int:
    # [/i]
    return curr // den
def replace(curr: int, a: int, b: int) -> int:
    # [A->B]
    return int(str(curr).replace(str(a), str(b)))

def press_button(val: int, op: str):
    result: int = 0
    match op:
        case 'oct':
            result = int(format(val, 'o'))
        case 'bksp':
            result = int(str(val)[:-1] or 0)
        case op if op.startswith('*'):
            result = multiply(val, int(op[1:]))
        case op if op.startswith('/'):
            result: int = divide(val, int(op[1:]))
        case op if '->' in op:
            a, b = op.split('->')
            result = replace(val, a, b)
        case _:
            # Assuming that the input will never be malformed.
            result = append(val, int(op))
    return result


def part_1():
    # Backporting the part 2 solution to replace my brute forced part 1
    # graph traversal
    seen = {0}
    fr = {0}
    for _ in range(3):
        fr: set[int] = {press_button(v, b) for v in fr for b in buttons} - seen
        seen.update(fr)

    print(f"Part 1 result: {sum(seen)}")

def part_2():
    # Great case for a graph.
    # Fun fact: doing this recursively would make Python throw a tantrum bc it only allows 1,000 levels of recursion.
    seen: set[int] = {0}
    stack: list[int] = [0]

    while stack:
        val = stack.pop()
        for b in buttons:
            new_val = press_button(val, b)
            if new_val <= 9999 and new_val not in seen:
                seen.add(new_val)
                stack.append(new_val)

    print(f"Part 2 result: {sum(seen)}")

if __name__ == "__main__":
    part_1()
    part_2()