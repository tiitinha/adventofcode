import re
from collections import defaultdict

with open("../input.txt") as f:
    mapping = dict()

    for line in f.readlines():
        connections = re.findall(r"([a-z]{3})", line)
        mapping[connections[0]] = connections[1:]
        
start = 'you'
S = 'svr'
A = 'fft'
B = 'dac'
E = 'out'

path_memo = defaultdict(int)

def count_routes(start_node, end_node, graph):
    memo = {}

    def helper(current_node):
        if current_node == end_node:
            return 1

        if current_node in memo:
            return memo[current_node]

        if current_node not in graph or not graph[current_node]:
            return 0

        paths = 0

        for neighbor in graph[current_node]:
            paths += helper(neighbor)

        memo[current_node] = paths
        return paths

    return helper(start_node)

S_A = count_routes(S, A, mapping)
A_B = count_routes(A, B, mapping)
B_E = count_routes(B, E, mapping)

print(S_A * A_B * B_E)
