f = open("Input.txt", "r");

forest = [];
forestdict = {};
height = 0;

#Enumerate every tree and its coordinates in the forest
for row, line in enumerate(f):

    forestdict[row] = {};
    for col, char in enumerate(line):  
        if(char == "#"):
            forest.append((row, col));
            forestdict[row][col] = True;
    height = height + 1;

f.close();

squares = 0;

for tree in forest:
#First, find all columns to the right of the current tree which contain another tree
    same_row_trees = []
    for col in forestdict[tree[0]]:
        if tree[1] < col:
            same_row_trees.append(col);

#If no trees were found to the right, we can safely ignore this tree    
    if(len(same_row_trees) == 0):
        continue;

#Second, for each column you got, calculate its distance to the right of the original tree and then check if there's another tree that same distance below.
#If there isnt, continue the loop.
    for col in same_row_trees:
        distance = col - tree[1]
        new_y = tree[0] + distance

        #Make sure the check isnt out of bounds.
        if(new_y > height - 1):
            continue;

        if col not in forestdict[new_y]:
            continue;
        
#Third, check if there's a corresponding tree the same distance below the original. If not, continue the loop.
        if tree[1] not in forestdict[new_y]:
            continue;
        squares = squares + 1;

print(squares);
