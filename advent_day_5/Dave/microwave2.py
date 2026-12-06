#!/usr/bin/env python3
import sys
import re

pattern_append = re.compile(r'^(\d+)$')
pattern_mul = re.compile(r'^\*(\d+)$')
pattern_div = re.compile(r'^/(\d+)$')
pattern_replace = re.compile(r'^(\d+)->(\d+)$')


def parse_button_combo(but:str, val: int) -> int:
    before = val
    print(f"but = {but}")
    if but == "bksp":
        val = val//10
    elif but == "oct":
        oct_str = oct(val)
        val = int(oct_str.removeprefix("0o"))
    elif match := pattern_replace.match(but):
        before = val
        char_digits = list(str(val))
        val = int("".join(char_digits).replace(match.group(1), match.group(2)))
    elif match := pattern_div.match(but):
        before = val
        val = before//int(match.group(1))
    elif match := pattern_mul.match(but):
        before = val
        val = before * int(match.group(1))
    elif match:= pattern_append.match(but):
        before = val
        char_digits = list(str(val))
        char_digits.extend(match.group(1))
        val = int("".join(char_digits))
    else:
        raise ValueError(f"print BAD BIUTTON {but}")


#    print(f"{before} -> {val}")

    #exclude values of more than 4 digit
    if (len(str(val)) > 4):
        return before
    else: 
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


    nums = [0]

    #Tracks is nums changes, since we just created it, it changed
    changed = True
    count = 0
    while changed and count < 1024: 

        new_values = []
        changed = False
        #for every value in the nums array add a button press.  If that produces a new value, add it to nums 
        for val in nums:
            for but in buttons:
                new_value =   parse_button_combo(but, val)
                if (new_value not in nums) and (new_value not in new_values):
                    new_values.append(new_value)
                    changed = True
        nums.extend(new_values)
        count += 1
        print(f"Values after {count} button presses {nums}")
    

    print('numbers found')
    nums.sort()
    for n in nums:
        print(f"{n}")

    print(f"total = {sum(nums)}")
if __name__ == "__main__":
    main()