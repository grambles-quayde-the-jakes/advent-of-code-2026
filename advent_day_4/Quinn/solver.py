from collections import Counter
from pathlib import Path


script_dir = Path(__file__).resolve().parent
input_file = script_dir / "input.txt"


def shortest_program(barcode):
    for length in range(1, len(barcode) + 1):
        pattern = [None] * length
        valid = True
        
        for index, color in enumerate(barcode):
            if color == "?":        
                continue
       
            slot = index % length
            if pattern[slot] is not None and pattern[slot] != color:
                valid = False
                break
       
            pattern[slot] = color
        
        if valid:
            return length

def main():
    
    with open(input_file, "r", encoding="utf-8") as file:
        working_list = [line.strip() for line in file.readlines()]

    total = sum(shortest_program(barcode) for barcode in working_list)
    print(total)
    print(shortest_program("".join(working_list)))
    
    
    
if __name__ == "__main__":
    main()