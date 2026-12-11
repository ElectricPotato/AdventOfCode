from typing import List

def parseA(filename):
    with open(filename) as file:
        lines = file.readlines()

    lines = [line.replace("\n","") for line in lines]

    return lines

def partA(lines: List[str]):
    acc = 2026
    for line in lines:
        line = line.split("acc = ")[1]
        if "if" in line:
            op, cond = line.split(" if acc ")

            if cond[0] == "<":
                condInt = int(cond.split("< ")[1])
                if not acc < condInt: continue
            else:
                condInt = int(cond.split("> ")[1])
                if not acc > condInt: continue
        else:
            op = line

        if "acc + " in op:
            #e.g. "acc + 48"
            operand = int(op.lstrip("acc + "))
            acc += operand
        else:
            #e.g. "3937 - acc"
            operand = int(op.rstrip("- acc"))
            acc = operand - acc 
    return acc

def partB(parsed):

    return None

def main():
    parsedA_example = parseA("einput.txt")
    result = partA(parsedA_example)
    print(result)
    assert result == 3545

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