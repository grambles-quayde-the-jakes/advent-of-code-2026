#!/usr/bin/env python3
import sys
import re
import copy
from dataclasses import dataclass, field


@dataclass
class Node:
    val: int
    con: list[int] = field(default_factory= list)


def main():
    nodes = []
    pattern = re.compile(r'^(\d+)-(\d+)(?:,(\d+))?(?:,(\d+))?(?:,(\d+))?$')
    
    if (len(sys.argv) != 2):
        printf("Must specifiy a map arg")
        return 0
    file_name = sys.argv[1]
    print("Using map {0}".format(sys.argv[1]))
    with open(file_name) as file:
        for line in file:
            match = pattern.match(line.strip())
            if match:
                node = Node(int(match.group(1)), con=[])
                for g in match.groups()[1:]:
                    if g is not None and g is not '':
                        node.con.append(int(g))
                nodes.append(node)
                print(f"node = {node}")

            else:
                raise ValueError(f"Bad line match line = {line}")

    #make sure every value has node
    new_nodes = []

    for node in nodes:
        for c in node.con:
            found = False
            for n in nodes:
                if n.val == c:
                    found = True
                    break;
            if not found:
                for n2 in new_nodes:
                    if n2.val == c:
                        found = True
                        break
                if not found:    
                    new_nodes.append(Node(val = c, con = []))

    for node in new_nodes:
        print(f"new_node = {node}")

    nodes.extend(new_nodes)

    print("print all nodes")
    for n in nodes:
        print(n)

    for node in nodes:
        for c in node.con:
            for n in nodes:
                if n.val == c:
                    if node.val not in n.con:
                        n.con.append(node.val)

    
    print("print all nodes after fix")
    for n in nodes:
        print(n)

    print("Time to build the grid")
    first_row = []   

    for node in nodes:
        if len(node.con) == 2:
            first_row.append(node)
            break;

    first_row_done = False
    cur_pos = 0
    while not first_row_done:
        found_edge = False
        for c in first_row[cur_pos].con:
            for n in nodes:
                #look for a side
                if (n not in first_row):
                    if n.val == c:
                        if len(n.con) == 3:
                            first_row.append(n)
                            cur_pos += 1
                            found_edge = True
                        elif n.val == c and len(n.con) == 2:
                            first_row.append(n)
                            first_row_done = True
                            found_edge = True
                        break;
            if found_edge:
                break;
        if not found_edge:
            raise ValueError("Could not find an edge for {first_row[cur_pos]}")

    side1_len = len(first_row)
    print(f"first_row = {first_row}")
    print(f"side_len = {side1_len}")
    if (len(nodes) % side1_len == 0):
        side2_len = len(nodes)//side1_len
        print(f"sides okay {side1_len} {side2_len}")
    else:
        raise ValueError("Bad sides {0} {1}".format(side1_len, len(nodes)))

    cols = side1_len
    rows = side2_len

    grid = []
    grid.extend(first_row)
    for ii in range(1,rows):
        #we are going to build the row one at a time
        #find left edge.
        node_above = grid[(ii-1)*cols]
        for c in node_above.con:
                if ii == 0:
                    if c != grid[(ii-1)*col+1].val:
                        for n in nodes:
                            if (c == n.val):
                                grid.append(n)
                                break;
                else:
                    if c != grid[(ii-1)*cols+1].val and c != grid[(ii-2)*cols].val:
                        for n in nodes:
                            if (c == n.val):
                                grid.append(n)
                                break;          

        #We have the edge, finish the row
        for jj in range(1, cols):
            for n in nodes:
                if (n.val in grid[ii*cols + (jj-1)].con) and (n.val in grid[(ii-1)*cols + (jj)].con) and (n not in grid):
                    grid.append(n)
                    break;


    print("grid")
    print(grid)

    #find the center
    print(f"rows = {rows} cols = {cols}")

    print(f"Center node {grid[(rows-1)//2*cols+(cols-1)//2]}")

    for ii in range(0,rows):
        for jj in range(0,cols):
            if (grid[ii*cols+jj].val == 1):
                print(f"1 ii={ii} jj={jj}")
                pos1 = [ii,jj]
            if (grid[ii*cols+jj].val == 2):
                print(f"2 ii={ii} jj={jj}")
                pos2 = [ii,jj]
            if (grid[ii*cols+jj].val == 3):
                print(f"3 ii={ii} jj={jj}")
                pos3 = [ii,jj]           
            if (grid[ii*cols+jj].val == 2026):
                print(f"2026 ii={ii} jj={jj}") 
                pos2026 = [ii,jj]

    #we are going to have to transform coordinates

    base1 = [47,30]
    base2 = [29,59]
    base3 = [56,35]

    base_del12 = [base2[0]-base1[0], base2[1] - base1[1]]
    base_del13 = [base3[0]-base1[0], base3[1] - base1[1]]  

    del12 = [pos2[0]-pos1[0], pos2[1]-pos1[1]]
    del13 = [pos3[0]-pos1[0], pos3[1]-pos1[1]] 

    print(f"base_del12 = {base_del12} base_del13 = {base_del13}")
    print(f"del12 = {del12} del13 = {del13}")



    grid_rot =[]
    print("grid_rot")
    for ii in range(0,rows):
        for jj in range(0, cols):
            grid_rot.append(grid[(rows-jj-1)*cols + ii])

    print(grid_rot)
    for ii in range(0,rows):
        for jj in range(0,cols):
            if (grid_rot[ii*cols+jj].val == 1):
                print(f"1 ii={ii} jj={jj}")
                pos1 = [ii,jj]
            if (grid_rot[ii*cols+jj].val == 2):
                print(f"2 ii={ii} jj={jj}")
                pos2 = [ii,jj]
            if (grid_rot[ii*cols+jj].val == 3):
                print(f"3 ii={ii} jj={jj}")
                pos3 = [ii,jj]           
            if (grid_rot[ii*cols+jj].val == 2026):
                print(f"2026 ii={ii} jj={jj}") 
                pos2026 = [ii,jj]

    del12 = [pos2[0]-pos1[0], pos2[1]-pos1[1]]
    del13 = [pos3[0]-pos1[0], pos3[1]-pos1[1]] 

    print(f"base_del12 = {base_del12} base_del13 = {base_del13}")
    print(f"del12 = {del12} del13 = {del13}")


    print(f"2026 position = {(pos2026[0]-pos1[0])+base1[0]} {(pos2026[1]-pos1[1])+base1[1]}")

    return 0









if __name__ == "__main__":
    main()