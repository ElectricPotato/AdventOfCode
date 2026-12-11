#assume each maze contains only one robot and one shelter
#use flood fill algorithm

from typing import List, Tuple

Grid = List[List[str]]
Coord = Tuple[int, int]

from typing import List

startChar = "@"
goalChar  = "S"
emptyChar = "."
wallChar  = "#"
directions = [(0, -1), (+1, 0), (0, +1), (-1, 0)]

def printGrid(grid: Grid) -> None:
    for line in grid: print("".join(line))

def parseA(filename) -> List[Grid]:
    with open(filename) as file:
        s = file.read()

    regions = s.split("\n\n")

    regions = [list(map(list, region.split())) for region in regions]

    return regions

def addDir(coord: Coord, dirIdx: int):
    dx, dy = directions[dirIdx]
    return (coord[0] + dx, coord[1] + dy)

def inBounds(coord: Coord, gridSize: Coord) -> bool:
    return 0 <= coord[0] < gridSize[0] and 0 <= coord[1] < gridSize[1]

def getGridSize(grid: Grid):
    return (len(grid[0]), len(grid))

def getCell(grid: Grid, c: Coord):
    if not inBounds(c, getGridSize(grid)):
        return None
    
    return grid[c[1]][c[0]]

def pathFind(startPos: Coord, grid: Grid) -> int:

    dist = 0
    visitedSpaces = [startPos]
    heads = [startPos]
    while len(heads) > 0:
        dist += 1
        newHeads = []
        for head in heads:
            for dir in range(4):
                c = addDir(head, dir)
                
                if getCell(grid, c) == goalChar:
                    return dist
                
                if getCell(grid, c) == emptyChar and c not in visitedSpaces:
                    newHeads += [c]
                    visitedSpaces += [c]
        heads = newHeads

    assert False, "no path found"

def findChar(char: str, grid: Grid) -> List[Coord]:
    result = []
    w, h = len(grid[0]), len(grid)
    for y in range(h):
        for x in range(w):
            if grid[y][x] == char:
                result += [(x, y)]
    return result



def solveRegion(grid: Grid):
    return sum(
        pathFind(startPos, grid)
        for startPos in findChar(startChar, grid)
    )

def partA(regions):
    #for region in regions:
    #    printGrid(region)
    #    print("---")

    result = 1
    for region in regions:
        result *= solveRegion(region)

    return result

def partB(parsed):

    return None

def main():
    parsedA_example = parseA("einput.txt")
    result = partA(parsedA_example)
    print(result)
    assert result == 48384

    parsedA = parseA("input.txt")
    result = partA(parsedA)
    print(result)
    #assert result == 

    result = partB(parsedA_example)
    print(result)
    assert result == None
    
    result = partB(parsedA)
    print(result)
    #assert result == 

    


if __name__ == '__main__':
    main()