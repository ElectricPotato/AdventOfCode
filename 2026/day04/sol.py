def parseA(filename):
    with open(filename) as file:
        lines = file.readlines()

    lines = [line.replace("\n","") for line in lines]

    return lines

def minLengthRepeat(s):
    for repeatLen in range(1, len(s) + 1):
        found = True
        for startIdx in range(repeatLen):
            chars = [s[idx] for idx in range(startIdx, len(s), repeatLen) if s[idx] != "?"]
            if any(c != chars[0] for c in chars):
                #this repeatLen doesnt work
                found = False
                break
        if found:
            return repeatLen

    assert False

def partA(lines):
    return sum(minLengthRepeat(s) for s in lines)

def partB(lines):
    return minLengthRepeat("".join(lines))

def main():
    parsedA_example = parseA("einput.txt")
    result = partA(parsedA_example)
    print(result)
    assert result == 16

    parsedA = parseA("input.txt")
    result = partA(parsedA)
    print(result)
    #assert result == 

    parsedB_example = parseA("einputB.txt")
    result = partB(parsedB_example)
    print(result)
    assert result == 16
    
    result = partB(parsedA)
    print(result)
    #assert result == 

    


if __name__ == '__main__':
    main()