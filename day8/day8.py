import math
coordinates = []
connected = ""
junctions = []

minDist = math.inf

with open("smallInput.txt", 'r') as f:
    for i in f:
        line = i.strip().split(",")
        coordinates.append(line)

    for first in range(len(coordinates)):
        for second in range(len(coordinates)):

            x1 = int(coordinates[first][0])
            y1 = int(coordinates[first][1])
            z1 = int(coordinates[first][2])

            x2 = int(coordinates[second][0])
            y2 = int(coordinates[second][1])
            z2 = int(coordinates[second][2])

            distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2) ** 0.5
            if(distance != 0 and distance < minDist):
                minDist = distance
                connected = str(distance)+","+str(first)+","+str(second)
                junctions.append(connected)
        minDist  = math.inf
        #print(distance)
    print(junctions)
        
