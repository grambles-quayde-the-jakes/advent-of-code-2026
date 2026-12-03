#!/usr/bin/env python3
import sys
allowed="roygbv"

def next_pos(pos):
    if (pos == 0):
        return 5
    else:
        return pos - 1

def distance_from_start(robot_program: str):
    total_pos = 0
    old_pos = 0
    print(f"program '{robot_program}'")

    for c in robot_program:
        pos = allowed.find(c)
        if (pos ==-1):
            raise ValueError(f"Illegal character: {c}")

        if(old_pos == pos): 
            total_pos += 6
        elif (pos < old_pos):
            total_pos += (6-(old_pos - pos))
        else:
            total_pos += pos-old_pos

        old_pos = pos
        #print (f"{c} : {pos} {total_pos}")

    return total_pos

def main():

    #let the robot's program be the argument, if not argument use the program in robot_program.txt
    if (len(sys.argv) >= 2):
        line = sys.argv[1]
    else:
        with open("robot_program.txt") as file:
            line = file.readline()
    
    d = distance_from_start(line)
    print(f"distance is {d}")

    prog_list = list(line)
    current_pos = 0
    for ii in range(len(prog_list)-1):
        found = False
        #search for the farthest available chracter
        while not found: 
            if allowed[current_pos] not in prog_list[ii:]:
                current_pos = next_pos(current_pos)
            else: 
                found = True
                pos = prog_list[ii:].index(allowed[current_pos])
                #print(f"ii={ii} pos = {pos}")
                c = prog_list[ii]
                prog_list[ii] = prog_list[pos+ii]
                prog_list[pos+ii] = c
        #test_str = "".join(prog_list)
        #print(f"{ii} {allowed[current_pos]} '{test_str}'")

    line = "".join(prog_list)
    print("sorted '{line}'")
    d = distance_from_start(line)
    print(f"new distance is {d}")
        


    return 0;


if __name__ == "__main__":
    main()
