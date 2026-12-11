def parseA(filename):
    with open(filename) as file:
        lines = file.readlines()

    lines = [line.replace("\n","") for line in lines]
    seed   = lines[0].split(": ")[1]
    start  = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])

    return (seed, start, length)

def partA(parsed):
    seed, start, length = parsed

    buffer = str(seed)
    stepN = 1
    while len(buffer) < (start + length):
        buffer += buffer[stepN - 1 : stepN * 2 - 1][::-1]
        stepN += 1

    return buffer[start - 1: start + length - 1]

def partB(parsed):

    return None

def main():
    parsedA_example = parseA("einput.txt")
    result = partA(parsedA_example)
    print(result)
    assert result == "dceacbed"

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