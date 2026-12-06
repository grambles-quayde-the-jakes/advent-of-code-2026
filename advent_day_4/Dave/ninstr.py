#!/usr/bin/env python3
import sys


def number_of_unique_chars(barcode: list[str]) -> int:
    unique = []
    for c in barcode:
        if (c != '?') and (c not in unique):
            unique.append(c)
    return len(unique)



def number_of_instructions(line: str) -> int:
    barcode = list(line)

    num_unique = number_of_unique_chars(barcode)

    print(f"num_unique={num_unique}")

    if (num_unique == 0):
        return 1

    n_instr = num_unique

    #we start with a minimal instruction list, which is the number of unique chars
    #We then map every character into the instruct list. if a two different letter try
    #to occupy the same position, we stop, increase the number of instructions by one, and try again.
    # We every letter occupies a spot, we're done. 

    count = 0
    #let's keep the loop to to 1024 to prevent an infinite loop
    while count < len(barcode):   
        instr_list = ['?'] * n_instr

        for ii in range(0, len(barcode)):
            pos = ii % n_instr
            if (barcode[ii] != '?'):
                if instr_list[pos] == '?':
                    instr_list[pos] = barcode[ii]
                elif instr_list[pos] != barcode[ii]: 
                    n_instr = n_instr + 1
                    break;
        else:
            #for loop completed without a two chars hitting the same instruction position
            return n_instr
        count = count + 1

    print("Fail to find instruction set")
    return -1


def main():
    if (len(sys.argv) != 2):
        print("Must specifiy a map arg")
        return 0
    total = 0
    mega_code = ''
    file_name = sys.argv[1]
    print("Analyzing {0}".format(sys.argv[1]))
    with open(file_name) as file:
        for line in file:
            line = line.strip()
            mega_code += line
            print(f"Anlayzing {line}")
            n_instructions = number_of_instructions(line)
            print(f"number of instruction: {n_instructions}")
            total += n_instructions

    print(f"total = {total}")

    print(f"mega_code = '{mega_code}'")
    n_instructions = number_of_instructions(mega_code)
    print(f"n_instructions = {n_instructions}")
    return 0











if __name__ == "__main__":
    main()