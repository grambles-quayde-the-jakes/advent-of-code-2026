#!/usr/bin/env python3



def main():
    # read in the text in file first
    ids = []
    with open("ids.txt", "r") as f_ids:
        for line in f_ids:
            id = int(line)
            ids.append(id)
    #used to verify the file read
    #for ii in ids:
    #   print(ii)
    
    # I can only think of how to brute force this right now, so let's create a histogram
    h_ids: dict[int, int] = {}

    for ii in range(len(ids)):
        if h_ids.get(ids[ii]) == None:
            #no entry yet, let's count
            count = 0
            for jj in range(ii,len(ids)):
                if ids[jj] == ids[ii]:
                    count = count + 1
            h_ids[ids[ii]] = count;

    sorted_h_ids = sorted(h_ids.items(), key=lambda item:item[1])
    for id,count in sorted_h_ids:
        print(f"{id},{count}")

    print("Top three")
    print(sorted_h_ids[-1])
    print(sorted_h_ids[-2])
    print(sorted_h_ids[-3]) 
    print("Multiply them together")
    print(sorted_h_ids[-1][0]*sorted_h_ids[-2][0]*sorted_h_ids[-3][0])
    print("Bottom Three")
    print(sorted_h_ids[0])
    print(sorted_h_ids[1])
    print(sorted_h_ids[2]) 
    print("Multiply them together")
    print(sorted_h_ids[0][0]*sorted_h_ids[1][0]*sorted_h_ids[2][0])


    return 0





if __name__ == "__main__":
    main()



