from math import floor

with open("../input.txt") as f:
    input_data = f.read().split("\n\n")

trees = [x.strip() for x in input_data[-1].split("\n")]
presents = dict()
n_of_boxes_filled = []

count = 0

for present in input_data[:-1]:
    index, shape = present.split(":")
    n_of_boxes = shape.count('#')
    shape = shape.strip().split("\n")
    presents[index] = shape
    n_of_boxes_filled.append(n_of_boxes)

for tree in trees:
    if not tree:
        break
    
    size, req_presents = tree.split(":")
    width, height = size.split("x")
    req_pres_list = [int(x) for x in req_presents.strip().split()]

    # check if enough 3x3 squares for all presents
    
    sum_of_presents = sum(req_pres_list)

    enough_squares = floor(int(height) / 3) * floor(int(width) / 3) >= sum_of_presents
    
    # check if too many boxes to be filled
    sum_of_boxes_filled = sum([a * b for a, b in zip(req_pres_list, n_of_boxes_filled)])

    enough_boxes = sum_of_boxes_filled < int(width) * int(height)

    # print(sum_of_presents, enough_squares, sum_of_boxes_filled, enough_boxes)
    
    if enough_boxes and enough_squares:
        count += 1

print(count)
