import re

with open("../test.txt") as f:
    input_data = [x.strip() for x in f.readlines()]

for line in input_data:
    indicator_light = [int(x == '#') for x in list(line[line.index("[") + 1 : line.index("]")])]
    schematics = [[int(num) for num in m.split(',')] for m in re.findall(r"\(([^)]+)\)", line)]
    requirements = [int(x) for x in line[line.index("{") + 1 : line.index("}")].split(',')]
    print(indicator_light, schematics, requirements)
    
