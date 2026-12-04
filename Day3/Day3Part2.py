class Vector:
    def __init__(self, x, y):
        self.x = x;
        self.y = y;

#calculate the area of a triangle
def calculateTriangleArea(p1, p2, p3):
    return abs((p1.x*(p2.y-p3.y) + p2.x*(p3.y-p1.y)+ p3.x*(p1.y-p2.y))/2.0);

#t1, t2, and t3 are the vertices of the triangle. p is the point to check.
def isPointInTri(p, t1, t2, t3):
    totalArea = calculateTriangleArea(t1, t2, t3);
    areaOne = calculateTriangleArea(p, t2, t3);
    areaTwo = calculateTriangleArea(t1, p, t3);
    areaThree = calculateTriangleArea(t1, t2, p);
    
    if (areaOne + areaTwo + areaThree) == totalArea:
        return True;
    else:
        return False;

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

#for tree in forest, get a list of all trees in a triangle extending out to the right distance width and extending down at a 45 degree angle.

#bump the width up to even so our third point is easy to calculate
if(width % 2 != 0):
    width += 1;

#first, calculate the three points of the triangle.
t1 = Vector(1,0);
t2 = Vector(width + 1, 0);
t3 = Vector(1, width);

for tree in forest:
    
    #then iterate through all the trees and see if they're inside the triangle
    treesToCheck = []
    for possibleTree in forest:

        if possibleTree == tree:
            continue;
        #normalize our possibleTree to have tree as its 0,0
        if(isPointInTri(subtractVector(possibleTree, tree), t1, t2, t3)):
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
