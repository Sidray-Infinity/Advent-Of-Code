
from collections import Counter

program = open("2.txt").read()
distTravelled = 0
block = "roygbv"
currPos = 0
colorOffset = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

for color in program:
    colorPos = colorOffset[color]
    if colorPos <= currPos:
        distTravelled += 6 - currPos + colorPos
    else:
        distTravelled += colorPos - currPos
        
    currPos = colorPos
    

print("Part1:", distTravelled)

distTravelled = 0
colorFreq = Counter(program)
currColor = 'r'
currPos = 0

for color in "rvbgyo": # Reverse traversal order of priority
    count = colorFreq[color]
    if count == 0:
        continue
    
    if currColor == color:
        distTravelled += 6 * count
        colorFreq[color] = 0
        continue
    
    currPos = colorOffset[currColor]
    colorPos = colorOffset[color]
    
    if colorPos <= currPos:
        colorDist = 6 - currPos + colorPos
    else:
        colorDist = colorPos - currPos
        
    distTravelled += colorDist + 6 * (count - 1)
    currColor = color
    colorFreq[color] = 0

print("Part2:", distTravelled)