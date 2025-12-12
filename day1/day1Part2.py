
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
            for j in range(0,int(degrees)):
                if(current == 0):
                    totalZeros += 1 
                    #print(direction,degrees,current)  
                current -= 1 
                current = current % 100
        else:
            for j in range(0,int(degrees)):
                if(current == 0):
                    totalZeros += 1  
                    #print(direction,degrees,current)  
                current += 1
                current = current % 100

            
print(totalZeros)