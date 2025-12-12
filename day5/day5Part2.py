fresh = set()
total = 0
# min = 999
# max = -999
changedMin = False
changedMax = False
finalRange = ()
lines = []

with open("input.txt", 'r') as f:
    for i in f:
        line = i.strip().split("-")
        #lines.append(line)
        if(len(line) == 2):
            first = line[0]
            second = line[1]
            mytuple = (int(first),int(second))
            lines.append(mytuple)
            # if(mytuple[0] < min):
            #     min = mytuple[0]
            # if(mytuple[1] > max):
            #     max = mytuple[1]

            # fresh.add(mytuple)             
            #print(fresh)
    #prevRange = range(lines[0][0],lines[0][1])        
    # for i in range(len(lines)-1):
    #     # print(max(int(lines[i][0]), int(lines[i+1][0])))
    #     diffRange = range(max(int(lines[i][0]), int(lines[i+1][0])), min(int(lines[i][-1]), int(lines[i+1][-1]))+1)
    #     print(diffRange)
    a = lines
b = []
for begin,end in sorted(a):
    if b and b[-1][1] >= begin - 1:
        b[-1][1] = max(b[-1][1], end)
    else:
        b.append([begin, end])

#print(b)

for i in b:
    #print(j[0],j[1])
    total += i[1] - i[0] + 1

print(total)

# 3-5
# 10-14
# 16-20
# 12-18
