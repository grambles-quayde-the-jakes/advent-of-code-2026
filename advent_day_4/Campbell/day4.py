# Advent of code, day 4
# Campbell (mouth hurty)

'''
PART 1
Rules:
1. The solution to each input can be no less than the number of unique letters in the input.
2. The worst case solution is the length of the input.
3. No input is longer than 8 characters (or so).
4. If there is only 1 unique established letter, the answer is inherently 1.
5. If there are NO established letters, the answer is 1.
'''

from itertools import batched, combinations
from pathlib import Path
script_dir = Path(__file__).resolve().parent

input_lengths: list[int] = []

def conflicts(a: str, b: str) -> bool:
    # Compares two substr. If chars at the same pos are not ?, and dont match, return True
    return any(x != y and x != '?' and y != '?' for x, y in zip(a, b))

def check_conflicts(subs: list[str]) -> bool:
    # True if any pair of sunstr conflicts
    return any(conflicts(p, q) for p, q in combinations(subs, 2))

def fits(code: str, n: int) -> bool:
    seen: dict[int, str] = {}
    for i, c in enumerate(code):
        if c == "?":
            continue
        col = i % n
        if seen.setdefault(col, c) != c:
            return False
    return True

with open(f"{script_dir}/input", 'r') as f:
    for ln in f:
        ln = ln.rstrip("\n")
        if len(set(ln) - {"?"}) <= 1:
            # If there are 0 or 1 unique letters, the number of required instructions is only 1.
            inputs = 1
        else:
            # Compare substr of an increasing lenth to see if any letters conflict
            instruction_len = 2
            while instruction_len < len(ln):
                working_ln = ln + '?' * (-len(ln) % instruction_len)
                subs: list[str] = [''.join(b) for b in batched(working_ln, instruction_len)]
                if not check_conflicts(subs):
                    break
                instruction_len += 1
            inputs = instruction_len

        input_lengths.append(inputs)

print(f"Part 1: Total instructions: {sum(input_lengths)}")

# PART 2: A single, very long barcode.

damaged_code = ""
with open(f"{script_dir}/input", 'r') as f:
    for ln in f:
        damaged_code += ln.rstrip('\n')

instruction_len = max(1, len(set(damaged_code) - {"?"}))
while instruction_len < len(damaged_code): #On^2 lol
    # i'm sleepy and tired of thinking
    if fits(damaged_code, instruction_len):
        break
    instruction_len += 1


print(f"Part 2: Smallest instructions: {instruction_len} ")