
### 1. read in txt file, put every char in a doubled list

f = open("input", "rt")
input_data = f.readlines()
f.close()

tree_map=[]

for i in input_data:
    l=[]
    i = i.strip()
    for j in i:
        l.append(j)

    tree_map.append(l)

squares=0
#tree_map=[['#','#'],['#','#']]
# print(tree_map)
squares=0
for row in zip(tree_map,range(len(tree_map))):
    for element in zip(row[0],range(len(row[0]))):
        # search pattern starting point
        if element[0] == "#" and element[1] < len(row[0])-1:
            print(f"found 1st # on: ({row[1],element[1]})")

            for e in zip(tree_map[row[1]][element[1]+1:], range(element[1]+1, len(row[0]))):
                # search for second # in line
                if e[0] == "#":
                    print(f"found the second # on: (f{row[1],e[1]})")
                    diff = e[1]-element[1]
                    #check if 3rd and 4th # are in map bounderies
                    if row[1] + diff < len(tree_map):
                        # check if 3rd and 4th # are in correct places to form a square
                        if tree_map[row[1]+diff][element[1]] == "#" and tree_map[row[1]+diff][e[1]] == "#":
                            squares = squares + 1                   
                            print("square found at: (f{row[1],element[1]}), (f{row[1],e[1]}), (f{row[1]+diff, element[1]}, (f{row[1]+diff, e[1]}") 

print(f"found {squares} squares")



