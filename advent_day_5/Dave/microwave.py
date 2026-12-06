#!/usr/bin/env python3
import sys
import re

def parse_button_combo(combo: tuple[str, str, str]) -> int:

    val: int = 0
    pattern_append = re.compile(r'^(\d+)$')
    pattern_mul = re.compile(r'^\*(\d+)$')
    pattern_div = re.compile(r'^/(\d+)$')
    pattern_replace = re.compile(r'^(\d+)->(\d+)$')

    for but in combo:
        print(f"but = {but}")
        if but == "bksp":
            before = val
            val = val//10
            print(f"'{but} {before} -> {val}")
        elif but == "oct":
            before = val
            oct_str = oct(val)
            val = int(oct_str.removeprefix("0o"))
            print(f"oct {before} -> {oct_str} -> {val}")
        elif but == "no":
            #do nothing
            print(f"{but} {val}")
        elif match := pattern_replace.match(but):
            before = val
            char_digits = list(str(val))
            val = int("".join(char_digits).replace(match.group(1), match.group(2)))
            print(f"{but} {before} -> {val}")
        elif match := pattern_div.match(but):
            before = val
            val = before//int(match.group(1))
            print(f"{but} {before} -> {val}")
        elif match := pattern_mul.match(but):
            before = val
            val = before * int(match.group(1))
            print(f"{but} {before} -> {val}")
        elif match:= pattern_append.match(but):
            before = val
            char_digits = list(str(val))
            char_digits.extend(match.group(1))
            val = int("".join(char_digits))
            print(f"{but} {before} -> {val}")

        else:
            raise ValueError(f"print BAD BIUTTON {but}")






    return val









def main():

    if (len(sys.argv) != 2):
        print("Must specifiy a map arg")
        return 0
    total = 0
    mega_code = ''
    file_name = sys.argv[1]
    print("Analyzing {0}".format(sys.argv[1]))
    with open(file_name) as file:
        line = file.readlines()
        buttons_string = line[0].strip()
        print(f"buttons_string = {buttons_string}")

    buttons = re.findall(r'\[(.*?)\]', buttons_string)
    print(f"buttons = {buttons}" )

    button_combo = [("no", "no", "no")]

    for but1 in buttons:
        button_combo.append((but1, "no", "no"))

    for but1 in buttons:
        for but2 in buttons:
            button_combo.append((but1, but2, "no"))

    for but1 in buttons:
        for but2 in buttons:
            for but3 in buttons:
                button_combo.append((but1, but2, but3))

    nums = [0]
    for ii in range(0,len(button_combo)):
        print(f"ii = {ii} {button_combo[ii]}")
        val = parse_button_combo(button_combo[ii])
        if val not in nums:
            nums.append(val)
        print(f"ii = {ii} val = {val}")

    print('number found')
    nums.sort()
    for n in nums:
        print(f"{n}")

    print(f"total = {sum(nums)}")
if __name__ == "__main__":
    main()