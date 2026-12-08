# Advent of Code Day 7 (part 2!)
# Campbell (very much disliked this problem and gave it its own file so it could think about what it's done.)

# This is not a place of honor.

import re

from fractions import Fraction
from pathlib import Path

AT_RE      = re.compile(r"(\w+) is at ([+-]?\d+),\s*([+-]?\d+)")
OFFSET_RE  = re.compile(r"(\w+) is ([+-]?\d+),\s*([+-]?\d+) from (\w+)")
BETWEEN_RE = re.compile(r"(\w+) is between (\w+) and (\w+)")

Row = dict[str, Fraction]

# A lot of this logic was lifted from SO posts and llm output that I barely understood. But it works???
# Don't vote for this one pls lol.

def build_rows(lines: list[str], axis: int) -> list[tuple[Row, Fraction]]:
    # Organze each line of input into an equation.
    rows = []
    for ln in lines:
        if m := AT_RE.fullmatch(ln):
            name, *xy = m.groups()
            rows.append(({name: Fraction(1)}, Fraction(int(xy[axis]))))
        elif m := OFFSET_RE.fullmatch(ln):
            name, dx, dy, ref = m.groups()
            rows.append(({name: Fraction(1), ref: Fraction(-1)}, Fraction(int((dx, dy)[axis]))))
        elif m := BETWEEN_RE.fullmatch(ln):
            name, a, b = m.groups()
            row: Row = {name: Fraction(2)}
            row[a] = row.get(a, 0) - 1
            row[b] = row.get(b, 0) - 1
            rows.append((row, Fraction(0)))
        else:
            raise ValueError(f"Unrecognised line: {ln!r}")
    return rows

def subtr(row: Row, k: Fraction, other: Row) -> Row:
    # row - k * other, del anything that cancels out to 0?
    out = dict(row)
    for name, c in other.items():
        out[name] = out.get(name, 0) - k * c
        if out[name] == 0:
            del out[name]
    return out

def solve(rows: list[tuple[Row, Fraction]]) -> dict[str, Fraction]:
    # I know this is called Gaussian Elimination.
    # But if you asked me to explain what that is in my own words, I would not be able to.
    pivots: dict[str, tuple[Row, Fraction]] = {}

    for row, const in rows:

        while known := next((v for v in row if v in pivots), None):
            k = row[known]
            prow, pconst = pivots[known]
            row = subtr(row, k, prow)
            const -= k * pconst

        if not row:
            if const != 0:
                raise ValueError("Equations contradict")
            continue

        v = next(iter(row))
        k = row[v]
        row = {n: c / k for n, c in row.items()}
        const /= k

        for p, (prow, pconst) in pivots.items():
            if v in prow:
                kk = prow[v]
                pivots[p] = (subtr(prow, kk, row), pconst - kk * const)
        
        pivots[v] = (row, const)
    return {v: const for v, (row, const) in pivots.items() if len(row) == 1}

def main() -> None:
    with open(Path(__file__).resolve().parent / "input") as f:
        lines = [ln.strip() for ln in f if ln.strip()]

    xs = solve(build_rows(lines, axis=0))
    ys = solve(build_rows(lines, axis=1))

    print((int(xs["X"]), int(ys["X"])))


if __name__ == "__main__":
    main()


# No great deed is commemerated here.