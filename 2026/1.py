from collections import Counter

ids = list(map(int, open("1.txt").read().split('\n')))
freq = Counter(ids)

sortedFreq = sorted(freq.items(), key=lambda x: x[1], reverse=True)

print("Part1:", sortedFreq[0][0] * sortedFreq[1][0] * sortedFreq[2][0])
print("Part2:", sortedFreq[-1][0] * sortedFreq[-2][0] * sortedFreq[-3][0])
