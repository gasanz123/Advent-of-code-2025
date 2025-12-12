fresh = set()
available = set()
intersections = 0

with open("input.txt", 'r') as f:
    for i in f:
        line = i.strip().split("-")
        if(len(line) == 2):
            first = line[0]
            second = line[1]
            mytuple = (int(first),int(second)+1)
            fresh.add(mytuple)             
            #print(fresh)
        elif(len(line[0]) != 0):
            available.add(int(line[0]))
            #print(available)

    for i in available:
        for j in fresh:
            #print(j[0],j[1])
            if i > j[0] and i < j[1]:
                intersections += 1
                break

    print(intersections)