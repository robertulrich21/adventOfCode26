
# map einlesen
# 
 

def possible_squares(n):
    squares=[]
    
    for i in range(n-1):
        square=[[0,i],[i,n-1],[n-1,n-i-1],[n-i-1,0]]
        squares.append(square)
    return squares

def check_map(forrest_map, pattern_list, startindex):
    matching_pattern=0
    for pattern in pattern_list:
        pattern_matches = True
        for point in pattern:
            if not forrest_map[startindex[0]+point[0]][startindex[1]+point[1]] == "#":
                pattern_matches = False
        if pattern_matches:
            matching_pattern = matching_pattern + 1
    return matching_pattern


def main(forrest_map):
    square_count=0
    max_N = len(forrest_map)
    for n in range(2,max_N+1):
        pattern_list = possible_squares(n)
        print(f"pattern_list für n={n}: {pattern_list}") 
        for row_ind in range(0,len(forrest_map)-n+1):

            for col_ind in range(len(forrest_map[0])-n+1):
                square_count = square_count + check_map(forrest_map, pattern_list, (row_ind, col_ind))

    print(f"Die Anzahl aller Quadrate ist: {square_count}")                  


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
main(tree_map)

