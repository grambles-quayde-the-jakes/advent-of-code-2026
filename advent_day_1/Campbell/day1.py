# Advent of Code, day 1.
# Campbell (is on heavy painkillers)

# Step 1: Analyze list of IDs, multiple the 3 most common together for the answer.

from collections import Counter
from pathlib import Path

script_dir = Path(__file__).resolve().parent

ids: list[int] = []
with open(f"{script_dir}/input.txt", 'r') as f:
    for id in f:
        ids.append(int(id))
counts = Counter(ids)
top_3 = counts.most_common(3)

top_product = 1
for tup in top_3:
    top_product *= tup[0]

print(f"Product of most common elements: {top_product}")

# Step 2

# Counter is so rude. No least_common() func, but we can call most_common w/o args and slice.
bottom_3 = counts.most_common()[:-3-1:-1]

bottom_product = 1
for tup in bottom_3:
    bottom_product *= tup[0]

print(f"Product of least common elements: {bottom_product}")
