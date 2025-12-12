grid=[]
gridAfter = []
neighbors = 0
acessible = 0
total = 0

with open("input.txt", 'r') as f:
    for i in f:
        line = list(i.strip())
        grid.append(line)
        gridAfter.append(line)

while(True):
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == '@':
                #print(i,j)
                for k in range(-1,2):
                    for l in range(-1,2):
                        if(k == 0 and l == 0):
                            continue
                        if  i+k >= 0 and j+l >= 0 and i+k < len(grid) and j+l < len(grid[i]) and grid[i+k][j+l] == '@':
                            neighbors += 1
                #print(neighbors)
                if(neighbors < 4):
                    #print(i,j)
                    acessible += 1
                    gridAfter[i][j] = 'x'
            neighbors = 0
    grid = gridAfter.copy()
    if(acessible > 0):
        total += acessible
    else:
        break
    acessible = 0
print(total)
