from collections import Counter
from pathlib import Path


script_dir = Path(__file__).resolve().parent
input_file = script_dir / "input.txt"

def main():
    
    with open(input_file, "r", encoding="utf-8") as file:
        working_list = [line.strip() for line in file.readlines()]

    
    top_3 = [item for item, count in Counter(working_list).most_common(3)]
    top_3 = [int(x) for x in top_3]
    print(top_3[0] * top_3[1] * top_3[2])
    
if __name__ == "__main__":
    main()