# Advent of Code Day 8
# Campbell

from typing import Any
import re

from math import isqrt
from pathlib import Path

BIG_NUMBER = 100000000000000

def read_input() -> dict[str, str | int]:
    script_dir = Path(__file__).resolve().parent
    text = (script_dir / "input").read_text()

    seed, start, length = re.findall(r":\s*(.+)", text)
    return {"seed": seed, "start": int(start), "length": int(length)}

def char_at(seed: str, p: int) -> str:
    L = len(seed)
    while p >= L:
        q = p - L
        n = (1 + isqrt(1 + 8 * q)) // 2
        k = q - n * (n - 1) // 2
        p = 2 * n - 2 - k
    return seed[p]

def main(pw_input: dict[str, str | int]) -> None:

    # PART 1
    pw1 = "".join(char_at(pw_input["seed"], pw_input["start"] - 1 + i) for i in range(pw_input["length"]))
    print(f"Part 1 Solution: {pw1}")

    # PART 2
    pw2 = "".join(char_at(pw_input["seed"], pw_input["start"] + BIG_NUMBER - 1 + i) for i in range(pw_input["length"]))
    print(f"Part 2 Solution: {pw2}")

if __name__ == "__main__":
    input = read_input()
    main(input)