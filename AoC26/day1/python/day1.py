with open("../input.txt") as f:
    raw_data = [int(x) for x in f.readlines()]

counts = {}
for val in raw_data:
    counts[val] = counts.get(val, 0) + 1

sorted_counts = sorted(counts.items(), key=lambda item: item[1])
# print(sorted_counts)

bigs = 1
smalls = 1
for i in range(3):
    bigs *= sorted_counts[-(i + 1)][0]
    smalls *= sorted_counts[i][0]

print(bigs, smalls)
