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

def partA(connections):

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

    #for line in scannedGrid:
    #    print(line)

    w, h = len(scannedGrid[0]), len(scannedGrid)
    x, y = w//2, h//2
    middle = scannedGrid[y][x]
    print(f"grid is {x}x{y}")

    return middle

def partB(parsed):

    return None

def main():
    parsedA_example = parseA("einput.txt")
    result = partA(parsedA_example)
    print(result)
    assert result == 6

    parsedA = parseA("input.txt")
    result = partA(parsedA)
    print(result)
    #assert result == 

    #result = partB(parsedA_example)
    #print(result)
    #assert result == None
    
    #result = partB(parsedA)
    #print(result)
    #assert result == 

    


if __name__ == '__main__':
    main()