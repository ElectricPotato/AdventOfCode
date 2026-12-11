from operations import *
from typing import List

def parseButton(button: str) -> Op:
    button = button[1:-1]

    if button[0] == "*":
        return OpMul(int(button[1:]))
    elif button[0] == "/":
        return OpDiv(int(button[1:]))
    elif button == "oct":
        return OpOct()
    elif button == "bksp":
        return OpBackspace()
    elif "->" in button:
        a, b = button.split("->")
        return OpChange(int(a), int(b))
    elif button.isdigit():
        return OpDigit(int(button))
    else:
        assert False, "button not parsed"

def parseA(filename):
    with open(filename) as file:
        lines = file.readlines()

    lines = [line.replace("\n","") for line in lines]

    buttons = list(map(parseButton, lines[0].split(" ")))

    return buttons


def partA(buttons: List[Op]):

    #[1->9] [*6] [6] [*9] [oct] [3] [bksp] [0->9] [/2]
    #[9] [*9] [/2] [1->9] [oct] [bksp]

    nPresses = 3
    levels = [set() for _ in range(nPresses + 1)]
    levels[0].add(0)

    for levelIdx in range(nPresses): 
        for x in levels[levelIdx]:
            for button in buttons:
                newX = button.do(x)
                #if it does not appear in any previous levels, add it to the next level
                if not any(newX in levels[i] for i in range(levelIdx + 1)):
                    levels[levelIdx + 1].add(newX)

    total = sum(sum(level) for level in levels)

    return total

def partB(buttons: List[Op]):
    levels = [set()]
    levels[0].add(0)

    levelIdx = 0
    while True:
        foundMore = False
        for x in levels[levelIdx]:
            for button in buttons:
                newX = button.do(x)
                if newX > 9999:
                    continue

                #if it does not appear in any previous levels, add it to the next level
                if not any(newX in levels[i] for i in range(levelIdx + 1)):
                    foundMore = True
                    if levelIdx + 1 > len(levels) - 1:
                        levels += [set()]
                    levels[levelIdx + 1].add(newX)

        if not foundMore:
            break

        levelIdx += 1

    total = sum(sum(level) for level in levels)

    return total

def main():
    parsedA_example = parseA("einput.txt")
    result = partA(parsedA_example)
    print(result)
    assert result == 4268

    parsedA = parseA("input.txt")
    result = partA(parsedA)
    print(result)
    #assert result == 

    result = partB(parsedA_example)
    print(result)
    assert result == 35332647
    
    result = partB(parsedA)
    print(result)
    #assert result == 

    


if __name__ == '__main__':
    main()