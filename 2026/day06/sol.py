from typing import List, Tuple

Grid = List[List[int]]
Coord = Tuple[int, int]

def parseA(filename):
    with open(filename) as file:
        lines = file.readlines()

    lines = [line.replace("\n","") for line in lines]

    connections = []

    for line in lines:
        nodeA, nodesB = line.split("-")

        nodeA = int(nodeA)
        nodesB = list(map(int, nodesB.split(",")))

        connections += \
            [tuple(sorted([nodeA, nodeB])) for nodeB in nodesB]


    return connections

def findConnectedNodes(connections, sourceNode):
    nodes = []
    for nodeA, nodeB in connections:
        if nodeA == sourceNode:
            nodes += [nodeB]
        if nodeB == sourceNode:
            nodes += [nodeA]

    return nodes

def connectionsToGrid(connections):
    #count connections to each node
    nodeConnectionN = {}
    for nodeA, nodeB in connections:
        if nodeA in nodeConnectionN:
            nodeConnectionN[nodeA] += 1
        else:
            nodeConnectionN[nodeA] = 1

        if nodeB in nodeConnectionN:
            nodeConnectionN[nodeB] += 1
        else:
            nodeConnectionN[nodeB] = 1

    cornerNodes = [node for node, connectionN in nodeConnectionN.items() if connectionN == 2]
    edgeNodes   = [node for node, connectionN in nodeConnectionN.items() if connectionN == 3]
    centreNodes = [node for node, connectionN in nodeConnectionN.items() if connectionN == 4]

    #strategy:
    # build up one line
    # start from the first corner node, continue along a connection to an edge node
    # (the first one that is listed to include the corner node)
    # keep following connected corner nodes until you come accross the next corner
    #
    # you can now build up the whole grid by following a connection to a new node,
    # one from each node in the line we have found

    #print(cornerNodes)
    #print(edgeNodes)
    #print(centreNodes)
    assert len(cornerNodes) == 4

    line = []
    line += [cornerNodes[0]]

    while True:
        connectedNodes = findConnectedNodes(connections, line[-1])
        nextNode = [node for node in connectedNodes if node not in line and node not in centreNodes][0]
        line += [nextNode]

        if line[-1] in cornerNodes:
            break

    scannedGridFlat = []
    scannedGrid = []

    scannedGridFlat += line
    scannedGrid += [line]

    while len(scannedGridFlat) < len(nodeConnectionN):
        #next line
        nextLine = []
        for node in line:
            connectedNodes = findConnectedNodes(connections, node)
            nextNode = [node for node in connectedNodes if node not in scannedGridFlat][0]
            nextLine += [nextNode]

        scannedGridFlat += nextLine
        scannedGrid += [nextLine]
        line = nextLine

    return scannedGrid


def partA(connections):
    grid = connectionsToGrid(connections)
    #for line in grid:
    #    print(line)

    w, h = len(grid[0]), len(grid)
    x, y = w//2, h//2
    middle = grid[y][x]
    #print(f"grid is {x}x{y}")

    return middle

def findLight(lightIdx: int, grid: Grid) -> Coord:
    result = []
    w, h = len(grid[0]), len(grid)
    for y in range(h):
        for x in range(w):
            if grid[y][x] == lightIdx:
                return (x, y)
            
    assert False, "not found"

def sub(a: Coord, b: Coord):
    return (a[0] - b[0], a[1] - b[1])

def add(a: Coord, b: Coord):
    return (a[0] + b[0], a[1] + b[1])

def rotateFlip(a: Coord, rotIdx: int, flip: int) -> Coord:
    if flip:
        y, x = a
    else:
        x, y = a

    return [
        ( x,  y),
        ( y, -x),
        (-x, -y),
        (-y,  x),
    ][rotIdx]

def partB(connections, lightIdxs, lightPositions, queryLightIdx):
    grid = connectionsToGrid(connections)

    lightGridPositions = \
        [findLight(lightIdx, grid) for lightIdx in lightIdxs]
    
    queryLightGridPosition = findLight(queryLightIdx, grid)
    
    #use first light as offset
    d1 = sub(lightPositions[1], lightPositions[0])
    d2 = sub(lightPositions[2], lightPositions[0])

    gridD1 = sub(lightGridPositions[1], lightGridPositions[0])
    gridD2 = sub(lightGridPositions[2], lightGridPositions[0])
    gridDQ  = sub(queryLightGridPosition, lightGridPositions[0])

    #print(d1)
    #print(d2)
    #print("---")
    #print(gridD1)
    #print(gridD2)
    #print(gridDQ)
    #print("---")

    #try all 8 posibilities
    nCorrect = 0
    for flip in range(2):
        for rotIdx in range(4):
            if d1 == rotateFlip(gridD1, rotIdx, flip > 0) and \
               d2 == rotateFlip(gridD2, rotIdx, flip > 0):
                dQ = rotateFlip(gridDQ, rotIdx, flip > 0)
                queryLightPosition = add(dQ, lightPositions[0])
                nCorrect += 1
                #print(rotIdx, flip > 0)
    
    assert nCorrect == 1

    return queryLightPosition

def main():
    print("part A example")
    parsedA_example = parseA("einput.txt")
    result = partA(parsedA_example)
    print(result)
    assert result == 6

    print("part A")
    parsedA = parseA("input.txt")
    result = partA(parsedA)
    print(result)
    #assert result == 

    print("part B example")
    result = partB(
        parsedA_example,
        lightIdxs      = [1, 2, 3],
        lightPositions = [(11, 20), (10, 22), (12, 20)],
        queryLightIdx  = 7
    )
    print(result)
    assert result == (12,22)

    print("part B")
    result = partB(
        parsedA,
        lightIdxs      = [1, 2, 3],
        lightPositions = [(47, 30), (29, 59), (56, 35)],
        queryLightIdx  = 2026
    )
    print(result)
    #assert result == 

    


if __name__ == '__main__':
    main()