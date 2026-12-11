from examples import Examples
from typing import List, Dict, Optional


def printTime(grid: List[List[str]]) -> int:
    times = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

    totalTime = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            positionFactor = 1 + y + 1000 * x
            time = times[grid[y][x]] if grid[y][x] in times else 0
            totalTime += positionFactor * time
    return totalTime

'''
        -> +x
    |
    v
    +y

connections order: Up, Right, Down, Left,
    0
    3 1
    2
'''
#Up, Right, Down, Left = 0, 1, 2, 3
directions = [(0, -1), (+1, 0), (0, +1), (-1, 0)]
connectionsConfig = {
    "|": "1010",
    "-": "0101",
    "F": "0110",
    "7": "0011",
    "J": "1001",
    "L": "1100",
    "#": "0000",
    ".": "????"
}
connections: Dict[str, List[Optional[bool]]] = {
    key: [{"1": True, "0": False, "?": None}[c] for c in s]
    for key, s in connectionsConfig.items()
}

def listReplace(xs, a, b):
    return [b if x == a else x for x in xs]

import copy

def printGrid(grid: List[List[str]]) -> None:
    for line in grid: print("".join(line))

def partialRepair(grid: List[List[str]]) -> List[List[str]]:
    newGrid = copy.deepcopy(grid)
    w, h = len(newGrid[0]), len(newGrid)

    #printGrid(newGrid)
    #print("--")

    while True:
        tilesRepaired = False
        for y in range(h):
            for x in range(w):
                if newGrid[y][x] != ".":
                    continue
                
                neighbourConnections = []
                for directionIdx in range(4):
                    dx, dy = directions[directionIdx]
                    newX, newY = x + dx, y + dy

                    if 0 <= newX < w and 0 <= newY < h:
                        gridCellContent = newGrid[newY][newX]
                        neighbourConnections += [
                            connections[gridCellContent][(directionIdx + 2) % 4]
                        ]
                    else:
                        #touching border of the grid, no connection there
                        neighbourConnections += [False]

                if neighbourConnections.count(True) == 2:
                    #replace any None with False
                    neighbourConnections = listReplace(neighbourConnections, None, False)

                elif neighbourConnections.count(False) == 2:
                    #replace any None with True
                    neighbourConnections = listReplace(neighbourConnections, None, True)

                if None not in neighbourConnections:
                    #find the type of tile that has these connections
                    newGrid[y][x] = [
                        k for k, v in connections.items() if v == neighbourConnections
                    ][0]
                    tilesRepaired = True

        #if tilesRepaired:
        #    printGrid(newGrid)
        #    print("--")
        #    input()

        if not tilesRepaired:
            break
        
    return newGrid

def parseA(filename: Optional[str] = None, s: Optional[str]= None) -> List[List[str]]:
    if filename is not None:
        with open(filename) as file:
            lines = file.readlines()
    elif s is not None:
        lines = s.split()
    else:
        assert False, "nothing provided"

    lines = [line.replace("\n","") for line in lines]

    return list(map(list, lines))

def partA(grid):
    partialRepaired = partialRepair(grid)
    return printTime(partialRepaired)

def partB(parsed):

    return None

def main():
    print("part A examples")
    for testcaseIn, testcaseOut in Examples:
        parsedA_example = parseA(s=testcaseIn)
        result = partA(parsedA_example)
        print(result)
        assert result == testcaseOut

    print("part A")
    parsedA = parseA(filename = "input.txt")
    result = partA(parsedA)
    print(result)
    #assert result == 

    #print("part B examples")
    #result = partB(parsedA_example)
    #print(result)
    #assert result == None
    
    #print("part B")
    #result = partB(parsedA)
    #print(result)
    #assert result == 

    


if __name__ == '__main__':
    main()