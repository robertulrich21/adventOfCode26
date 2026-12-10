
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

print(tree_map)
### 2. iterate over all char that are #  --> set index:

# the index, that shows the left top corner of the squares
pattern_index = [0,0]
# the number the next # is from the pattern index
count_to_next = [0,0]

for row_index in range(len(tree_map)):
    for col_index in range(len(tree_map[0])):
        if tree_map[row_index][col_index] == "#":
            patern_index=[row_index,col_index]
            
### 3. count where the next # is in the row, if there is no # skip iteration
        for i in range(col_index, len(tree_map[row_index])):
            if 

### 4. test if map[index+count][index] und map[index+count][index+count] ist # 
###     wenn ja: add number of rectangles
###     wenn nein: skip


