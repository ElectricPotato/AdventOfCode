from testcases import testCases

def parseA(filename = None, s = None):

    if filename is not None:
        with open(filename) as file:
            s = file.read()

    lines = s.split("\n")[:-1]

    return lines

treeChar = "#"
emptyChar = "."

'''
#not useful here
def removeRowsAndColumns(lines):
    #clear empty rows
    rowsBefore = len(lines)
    lines = list(filter(lambda x: treeChar in x, lines))
    rowsCleared = len(lines) - rowsBefore

    #clear empty columns
    emptyColumnIndexes = []
    for i in range(len(lines[0])):
        if treeChar not in [line[i] for line in lines]:
            emptyColumnIndexes += [i]
    lines = [
        [line[i] for i in range(len(lines[0]))
         if i not in emptyColumnIndexes]
    for line in lines]
    columnsCleared = len(emptyColumnIndexes)

    print(f"rows cleared {rowsCleared}, columns cleared {columnsCleared}")
    return lines
'''

def partA(lines):
    #for line in lines: print("".join(line))
    totalSquares = 0
    
    for lineIdx in range(len(lines)):
        for charStartIdx in range(len(lines[0]) - 1):
            if lines[lineIdx][charStartIdx] != treeChar: continue

            squareSizeMax = min(
                len(lines[0]) - charStartIdx,
                len(lines) - lineIdx
            )

            for squareSize in range(1, squareSizeMax):
                #given lineIdx, charStartIdx, squareSize, check its a complete square
                if lines[lineIdx][charStartIdx + squareSize]              == treeChar and \
                   lines[lineIdx + squareSize][charStartIdx]              == treeChar and \
                   lines[lineIdx + squareSize][charStartIdx + squareSize] == treeChar:
                    totalSquares += 1

    return totalSquares

#p0,p1
#p2,p3

def displaySquare(w, h, corners):
    board = [[emptyChar for _ in range(w)] for _ in range(h)]
    for x, y in corners:
        board[y][x] = treeChar
    for line in board:
        print("".join(line))

#square at any angle
def partB(lines, printSquares = False):
    totalSquares = 0
    w, h = len(lines[0]), len(lines)

    for p0Y in range(h - 1):
        for p0X in range(w):
            if lines[p0Y][p0X] != treeChar: continue

            for p1X in range(p0X + 1, w):
                dx = p1X - p0X
                for p1Y in range(p0Y, h):
                    dy = p1Y - p0Y
                    #if its tilted (more? less?) than 45 degrees, ignore it to not count squares twice
                    #if abs(dx) >= abs(dy): continue

                    #p0X,Y and p1X,Y is always in range
                    #check if the other two corners are in range
                    p2X, p2Y = p1X - dy, p1Y + dx
                    p3X, p3Y = p0X - dy, p0Y + dx

                    if not (0 <= p2X <= (w - 1) and \
                            0 <= p2Y <= (h - 1) and \
                            0 <= p3X <= (w - 1) and \
                            0 <= p3Y <= (h - 1)):
                        continue
                       
                    if not (lines[p1Y][p1X] == treeChar and \
                            lines[p2Y][p2X] == treeChar and \
                            lines[p3Y][p3X] == treeChar):
                        continue

                    totalSquares += 1

                    if printSquares:
                        corners = [(p0X, p0Y), (p1X, p1Y), (p2X, p2Y), (p3X, p3Y)]
                        print("---")
                        print(f"dx {dx}, dy {dy}")
                        displaySquare(w, h, corners)
                        print("---")


    return totalSquares

def main():
    printTestcases = False

    print("part A examples")
    for testIn, testOutA, testOutB in testCases:
        parsedA_example = parseA(s = testIn)
        if printTestcases:
            print(testIn[:-1])
        result = partA(parsedA_example)
        if printTestcases:
            print(result, testOutA)
            print()
        assert result == testOutA

    print("part A")
    parsedA = parseA("input.txt")
    result = partA(parsedA)
    print(result)
    #assert result == 

    print("part B examples")
    for testIn, testOutA, testOutB in testCases:
            parsedA_example = parseA(s = testIn)
            if printTestcases:
                print(testIn[:-1])
            result = partB(parsedA_example, printSquares=printTestcases)
            if printTestcases:
                print(result, testOutB)
                print()
            assert result == testOutB

    print("part B")
    result = partB(parsedA)
    print(result)
    #assert result == 


if __name__ == '__main__':
    main()