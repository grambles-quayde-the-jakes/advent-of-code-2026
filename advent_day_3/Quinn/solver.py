from collections import Counter
from pathlib import Path


script_dir = Path(__file__).resolve().parent
input_file = script_dir / "input.txt"


def main():
    squares = 0
    with open(input_file, "r", encoding="utf-8") as file:
        grid = [line.strip() for line in file.readlines()]
        
    for ri, row in enumerate(grid):
        hits = [i for i, val in enumerate(row) if val == "#"]
            
        for i, hit in enumerate(hits):
            for right in hits[i+ 1:]:
                side = right - hit
                bottom = ri + side
                if bottom < len(grid) and grid[bottom][hit] == "#" and grid[bottom][right] == "#":
                    squares += 1
                

    print(squares)
    
if __name__ == "__main__":
    main()