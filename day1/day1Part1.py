
start = 50
current = start
#print(current)
totalZeros = 0

with open("input.txt", 'r') as f:
    for i in f:
        line = i.strip()
        direction = line[0]
        degrees = line[1:]
        if(direction == "L"):
            current -= int(degrees)
            current = current % 100
        else:
            current += int(degrees)
            current = current % 100
        #print(direction,degrees,current)
        if(current == 0):
            totalZeros += 1    
            
print(totalZeros)