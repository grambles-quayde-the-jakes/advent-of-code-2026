import sys

rows : int = 0
cols : int = -1

def to_ind(x: int, y: int) -> int: 
    return x + y*cols


def find_rects_rot(corner: int, map):
    c1x : int  = corner % cols;
    c1y : int = corner // cols;
    rects = []
    print("searching x {0} y {1}".format(c1x,c1y))
    print("map len = {0}".format(len(map)))
    #Search the entire grid for other trees.   Then create a vector, check left and right handed squares
    for ii in range(0, rows*cols):

        if (ii != corner and map[ii] == '#'):  #found another potential corner
            c2x = ii % cols
            c2y = ii // cols
            print(f"Found c2x = {c2x} c2y = {c2y} rows = {rows} cols = {cols}")
            dx = c2x - c1x;
            dy = c2y - c1y


            #note on rotation (little confustion because graph up side down)
            #for 'right' rotation we swap dx and dy and negate dx
            #for 'left rotation we swap dx and y and negate dy

            #check right
            dxr = dy
            dyr = -dx

            c3x = c2x + dxr
            c3y = c2y + dyr
            print(f"Found c3x = {c3x} c3y = {c3y}")
            if (c3x < cols and c3x >= 0 and c3y < rows and c3y >= 0 and map[to_ind(c3x,c3y)] == '#'):
                #found a third corner, rotate right again and look for another corner
                dxrr = dyr
                dyrr = -dxr
                c4x = c3x + dxrr
                c4y = c3y + dyrr
                print(f"Found c4x = {c4x} c4y = {c4y}")

                if (c4x < cols and c4x >= 0 and c4y < rows and c4y >= 0 and map[to_ind(c4x,c4y)] == '#'):
                    #found forth corner, we have a rect.
                    c_ind = [to_ind(c1x,c1y), to_ind(c2x,c2y), to_ind(c3x,c3y), to_ind(c4x,c4y)]
                    c_ind.sort()
                    rects.append((c_ind[0],c_ind[1],c_ind[2],c_ind[3]))

            #check left
            dxr = -dy
            dyr = dx

            c3x = c2x + dxr
            c3y = c2y + dyr
            print(f"Found c3x = {c3x} c3y = {c3y}")
            if (c3x < cols and c3x >= 0 and c3y < rows and c3y >= 0):
                print("{0} {1}".format(to_ind(c3x,c3y),map[to_ind(c3x,c3y)]))
            if (c3x < cols and c3x >= 0 and c3y < rows and c3y >= 0 and map[to_ind(c3x,c3y)] == '#'):
                #found a third corner, rotate right again and look for another corner
                dxrr = -dyr
                dyrr = dxr
                c4x = c3x + dxrr
                c4y = c3y + dyrr
                print(f"Found c4x = {c4x} c4y = {c4y}")
                if (c4x < cols and c4x >= 0 and c4y < rows and c4y >= 0 and map[to_ind(c4x,c4y)] == '#'):
                    #found forth corner, we have a rect.
                    c_ind = [to_ind(c1x,c1y), to_ind(c2x,c2y), to_ind(c3x,c3y), to_ind(c4x,c4y)]
                    c_ind.sort()
                    rects.append((c_ind[0],c_ind[1],c_ind[2],c_ind[3]))


        
    return rects

def main():
    global rows, cols
    map = []

    if (len(sys.argv) != 2):
        printf("Must specifiy a map arg")
        return 0
    file_name = sys.argv[1]
    print("Using map {0}".format(sys.argv[1]))
    with open(file_name) as file:
        for line in file:
            if (cols == -1):
                cols = len(line.strip())
                print(f"found map with cols = {cols}")
            #check that all lines have same collumns as first line
            if (cols != len(line.strip())):
                print("Badly formated map file, must be square {0} {1} {2}".format(rows, cols, len(line)))
                return 0;

            rows += 1;
            map.extend(list(line.strip()))
    print(f"cols = {cols} rows = {rows}")
    for ii in range(0, len(map), cols):
        print("{0} {1}".format(ii,map[ii:ii+cols]))

    rects = []

    for ii in range(0, len(map)):

        if (map[ii] == '#'):
            new_rects = find_rects_rot(ii, map)
            print("return {0}".format(new_rects))
            
            for rr in new_rects:
                if rr not in rects:
                    rects.append(rr)

    print("all rects {0}".format(rects))

    print("number of rects = {0}".format(len(rects)))

    return 0;




if __name__ == "__main__":
    main()