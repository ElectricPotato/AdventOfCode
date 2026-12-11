from typing import List, Dict
from location import *

def parseDirective(line):
    locationName, directive = line.split(" is ")
    if "at" in directive:
        #e.g. A is at 10606,13707
        xStr, yStr = directive.lstrip("at ").split(",")
        l = LocLit(int(xStr), int(yStr))
    elif "from" in directive:
        #e.g. B is +17,-161 from A
        xy, startLoc = directive.split(" from ")
        xStr, yStr = xy.split(",")
        l = LocRel(int(xStr), int(yStr), startLoc)
    elif "between" in directive:
        #e.g. D is between E and B
        a, b = directive.lstrip("between ").split(" and ")
        l = LocBetween(a, b)
    else:
        assert False, "line not parsed"

    return (locationName, l)

def parseA(filename):
    with open(filename) as file:
        lines = file.readlines()

    lines = [line.replace("\n","") for line in lines]

    locations: Dict[str, Location] = {}

    for line in lines:
        locationName, l = parseDirective(line)
        locations[locationName] = l

    return locations

def partA(locations: Dict[str, Location]):
    return locations["SHOVEL"].getLoc(locations)

def partB(parsed):

    return None

def main():
    parsedA_example = parseA("einput.txt")
    result = partA(parsedA_example)
    print(result)
    assert result == (10185,13797)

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