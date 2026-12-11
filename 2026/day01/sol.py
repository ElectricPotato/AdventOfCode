from typing import List

def parseA(filename):
    with open(filename) as file:
        lines = file.readlines()

    lines = [line.replace("\n","") for line in lines]
    numbers = list(map(int, lines))

    return numbers

def freq_table(xs: list) -> dict:
    table = {}
    for x in xs:
        if x in table:
            table[x] += 1
        else:
            table[x] = 1

    table = list(table.items())
    table.sort(key=lambda a: a[1], reverse=True)
    return table

def fold(xs: List[int], f, start: int):
    acc = start
    for x in xs:
        acc = f(acc, x)

    return acc

def product(xs):
    return fold(xs, lambda a, b: a * b, 1)

def partA(parsed):
    most_common = [x[0] for x in freq_table(parsed)[:3]]
    print(most_common)
    return product(most_common)

def partB(parsed):
    least_common = [x[0] for x in freq_table(parsed)[-3:]]
    print(least_common)
    return product(least_common)

def main():
    parsedA_example = parseA("einput.txt")
    result = partA(parsedA_example)
    print(result)
    assert result == 186276

    parsedA = parseA("input.txt")
    result = partA(parsedA)
    print(result)
    #assert result == 33712536

    result = partB(parsedA_example)
    print(result)
    assert result == 193050
    
    result = partB(parsedA)
    print(result)
    #assert result == 

    


if __name__ == '__main__':
    main()