def repeats(string):
    for x in range(1, len(string)):
        substring = string[:x]

        if substring * (len(string)//len(substring)) == string and len(string)//len(substring) > 1:
            return True

    return False

sum = 0

with open("input.txt", 'r') as f:
    for i in f:
        entries = i.strip().split(",")
        entries[:] = [entry for entry in entries if entry]
        for entry in entries:
            interval = entry.split("-")
            start = int(interval[0])
            finish = int(interval[1])
            for j in range(start,finish+1):
                if(repeats(str(j))):
                    #print(j)
                    sum += j

    print(sum)           