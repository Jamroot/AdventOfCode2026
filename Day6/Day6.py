import math;

f = open("Input.txt", "r");

input = f.readlines();

f.close();

nodes = dict();

def addConnection(node, conn):
    node = node.strip();
    conn = conn.strip();
    if(node not in nodes):
        nodes[node] = set();
    nodes[node].add(conn);

for line in input:
    parse = line.split('-');
    main = parse[0];
    connections = parse[1].split(',');
    
    for conn in connections:
        addConnection(main, conn);
        addConnection(conn, main);

area = len(nodes);
sideLen = int(math.sqrt(area));

#build a two dimensional array to store our grid in
grid = [[None for _ in range(sideLen)] for _ in range(sideLen)];

startKey = None

#find a random corner to start with
for key in nodes:
    if(len(nodes[key]) == 2):
        startKey = key;
        break;

#Part 2 setup
importantLights = {"1", "2", "3", "2026"};
importantCoordinates = dict();

def addConnToGrid(conn, src, x, y):
    if conn in importantLights:
        importantCoordinates[conn] = [sideLen - x, sideLen - y];
    grid[x][y] = conn;
    nodes[conn].remove(src);

#initial setup
grid[0][0] = startKey;
for conn in nodes[startKey]:
    if grid[1][0] is None:
        addConnToGrid(conn, startKey, 1, 0);
    else:
        addConnToGrid(conn, startKey, 0, 1);

for y in range(sideLen - 1):
    if y != 0:
        for conn in nodes[grid[0][y]]:
            if conn in nodes[grid[1][y-1]]:
                addConnToGrid(conn, grid[0][y], 1, y);
            else:
                addConnToGrid(conn, grid[0][y], 0, y + 1);
    for x in range(1, sideLen):
        for conn in nodes[grid[x][y]]:
            if conn in nodes[grid[x - 1][y + 1]]:
                addConnToGrid(conn, grid[x][y], x, y+1); 
            else:
                addConnToGrid(conn, grid[x][y], x+1, y);

if sideLen%2 == 1:
    middle = (sideLen//2);
else:
    middle = sideLen/2 - 1;

print("Middle Number: ", grid[middle][middle]);
#its trivial to solve part 2 by hand with these.
print(importantCoordinates);

