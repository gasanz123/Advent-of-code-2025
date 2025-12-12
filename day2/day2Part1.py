import re
def repeatingDigits(string):
    return string[0:round(len(string)/2)] == string[round(len(string)/2):len(string)]  

sum = 0

with open("input.txt", 'r') as f:
    for i in f:
        entries = i.strip().split(",")
        entries[:] = [entry for entry in entries if entry]
        for entry in entries:
            #print(entry," vnos")
            interval = entry.split("-")
            start = int(interval[0])
            finish = int(interval[1])
            for j in range(start,finish+1):
                if(repeatingDigits(str(j))):
                    sum += j

    print(sum)           