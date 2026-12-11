def parseA(filename=None, s=None):

    if filename is not None:
        with open(filename) as file:
            lines = file.readlines()

        lines = [line.replace("\n","") for line in lines]
        s = lines[0]

    letterOrder = "roygbv"
    return [letterOrder.index(c) for c in s]

def partA(waypoints):
    distance = 0
    for waypoint in waypoints:
        d = (waypoint - distance % 6 )
        if d <= 0: d += 6
        distance += d
    return distance

def partB(parsed):
    reordered = list(parsed)
    reordered.sort(reverse=True)

    #move 0s to the front
    zeros = reordered.count(0)
    for i in range(zeros): reordered.remove(0)
    reordered = [0] * zeros + reordered

    return partA(reordered)

def main():
    testCases = [
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ]
    for testIn, testOut in testCases:
        parsedA_example = parseA(s=testIn)
        result = partA(parsedA_example)
        print(result, testOut)
        assert result == testOut

    parsedA = parseA(filename="input.txt")
    result = partA(parsedA)
    print(result)
    #assert result == 

    testCases = [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("roygbvroygbvroygbv", 103),
    ]

    for testIn, testOut in testCases:
        parsedA_example = parseA(s=testIn)
        result = partB(parsedA_example)
        print(result, testOut)
        assert result == testOut
    
    result = partB(parsedA)
    print(result)
    #assert result == 

    


if __name__ == '__main__':
    main()