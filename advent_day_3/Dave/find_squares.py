import sys


def find_rects(corner: int, map, rows : int, cols : int):
    row : int  = corner//cols;
    col : int = corner%cols;
    rects = []
    print("searching row {0} col {1}".format(row,col))
    print("map len = {0}".format(len(map)))
    #Search the row for another potential corner, then check if its a square
    for ii in range(row*cols, (row+1)*cols):
        rtl = rtr = -1
        #look for a corner in the row.  check if its a sqaure
        if (ii != corner and map[ii] == '#'): 
            print(f"found corner at ii = {ii}") 
            if (ii < corner):
                rtl = ii
                rtr = corner
                side = corner - ii
            else:
                rtl = corner
                rtr = ii
                side = ii - corner

            print(f"row = {row} side = {side} rows {rows}")
            if (row + side < rows):
                if (map[rtl + side*cols] == '#' and map[rtr + side*cols] == '#'):
                    rect = (rtl,rtr, rtl + side*cols, rtr + side*cols)
                    rects.append(rect)
                    print("found a rect {0}".format(rects[-1]))

            if (row - side >= 0):           
                if (map[rtl - side*cols] == '#' and map[rtr - side*cols] == '#'):
                    rect = (rtl - side*cols, rtr - side*cols, rtl,rtr)
                    rects.append(rect)
                    print("found a rect {0}".format(rects[-1]))
        
    return rects

def main():
    rows: int = 0
    cols: int = -1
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
            new_rects = find_rects(ii, map , rows, cols)
            print("return {0}".format(new_rects))
            
            for rr in new_rects:
                if rr not in rects:
                    rects.append(rr)

    print("all rects {0}".format(rects))

    print("number of rects = {0}".format(len(rects)))

    return 0;




if __name__ == "__main__":
    main()