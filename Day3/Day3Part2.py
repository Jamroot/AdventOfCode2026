class Vector:
    def __init__(self, x, y):
        self.x = x;
        self.y = y;

def isPointDownToRight(v1, v2):
    return v1.x < v2.x and v1.y <= v2.y;

def rotateVector(vector):
    return Vector(-vector.y, vector.x);

def subtractVector(v1, v2):
    return Vector(v1.x - v2.x, v1.y - v2.y);

def addVector(v1, v2):
    return Vector(v1.x + v2.x, v1.y + v2.y);

def checkIfVectorInTrees(vector):
    if(vector.y not in forestDict):
        return False;
    if(vector.x not in forestDict[vector.y]):
        return False;
    return True;

f = open("Input2.txt", "r");

forest = [];
forestDict = {};
width = 0;
height = 0;
first = True;

#enumerate every tree and its coordinates in the forest
for row, line in enumerate(f):
    #get the width of the input data
    #and initialize our column based tree
    if(first):    
        first = False;
        width = len(line.strip());

    forestDict[row] = {};
    for col, char in enumerate(line):  
        if(char == "#"):
            forest.append(Vector(col, row));
            forestDict[row][col] = True;
    height = height + 1;

f.close();

squares = 0;

#for tree in forest, get a list of all trees down and to the right of the starting triangle

for tree in forest:
    
    treesToCheck = []
    for possibleTree in forest:

        if possibleTree == tree:
            continue;
        #normalize our possibleTree to have tree as its 0,0
        if(isPointDownToRight(tree, possibleTree)):
            treesToCheck.append(possibleTree);

    if len(treesToCheck) == 0:
        continue;
#for each of those points, calculate the vector from the first tree to them and rotate it 90 degrees to find the third corner of the square.
#do that again for the fourth corner
    for point in treesToCheck:
        diffVector = subtractVector(point, tree);
        diffVector = rotateVector(diffVector);
        corner3 = addVector(point, diffVector)
        diffVector = rotateVector(diffVector);
        corner4 = addVector(corner3, diffVector);
        if checkIfVectorInTrees(corner3) and checkIfVectorInTrees(corner4):
            squares += 1;
    
#add that vector to the previous point, and check if there's a tree at the new point. Repeat once more, if there's a tree there we have a square.

print(squares);
