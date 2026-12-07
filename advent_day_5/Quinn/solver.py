from itertools import product
from pathlib import Path


script_dir = Path(__file__).resolve().parent
input_file = script_dir / "input.txt"


def main():
    with open(input_file, "r") as f:
        commands = [token.strip("[]") for token in f.read().split()]
        
    all_combos = [combo for r in [1, 2, 3] for combo in product(commands, repeat=r)]
    run_combos(all_combos)
    run_part_two(commands)

def run_part_two(commands):
    results = {0}
    pending = [0]
    
    while pending:
        current = pending.pop()
        for command in commands:
            value = button(command, current)
            if value <= 9999 and value not in results:
                results.add(value)
                pending.append(value)
    print(sum(results))
        
def run_combos(combos):
    results = {0}
    for combo in combos:
        input = 0
        for button_press in combo:
            buffer = input
            input = button(button_press, input)
            if input > 9999:
                input = buffer
        results.add(input)
    print(sum(results))

    
def button(command, input):
    match command:
        case "1->9":
            output = int(str(input).replace("1", "9"))
        case "*6":
            output = input * 6
        case "6":
            if input == 0:
                output = 6
            else:
                output = int(str(input) + "6")
        case "*9":
            output = input * 9
        case "oct":
            output = int(f"{input:o}")
        case "3":
            if input == 0:
                output = 3
            else:
                output = int(str(input)+ "3")
        case "bksp":
            output = input // 10
        case "0->9":
            output = int(str(input).replace("0", "9"))
        case "/2":
            output = input//2
        case _:
            raise ValueError(f"Unknown command: {command}")
        
    return output
        
    
if __name__ == "__main__":
    main()