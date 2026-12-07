from collections import Counter
from pathlib import Path


script_dir = Path(__file__).resolve().parent
input_file = script_dir / "input.txt"

key = ["r", "o", "y", "g", "b", "v"]
sortkey = key.copy()
sortkey.append(sortkey.pop(0))

def main():
    
    with open(input_file, "r", encoding="utf-8") as file:
        program = file.read().strip()
    
    program = "".join(sorted(program, key=sortkey[::-1].index))  
    
    moves = 0
    key_pointer = 0
    for char in program:
        if key[key_pointer] == char:
            moves += 6
            continue
        while True:
            key_pointer += 1
            moves += 1
            if key_pointer == len(key):
                key_pointer = 0
            if key[key_pointer] == char:
                break
            

    print(moves)
        
    
if __name__ == "__main__":
    main()