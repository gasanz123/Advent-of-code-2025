with open("inputSmall.txt", 'r') as f:
    for i in f:
        line = i.strip().split(",")
        print(line)

    # draw hastags at given locations
    # draw the largest possible rectangle
    # print the area of that rectangle