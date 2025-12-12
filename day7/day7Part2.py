image = []
counter = 0

with open("input.txt", 'r') as f:
    for i in f:
        line = i.strip()
        image.append(list(line))

    
    for i in range(1,len(image)):
        for j in range(len(image[i])):
            #print(image[i-1][j] == '.')
            if image[i-1][j] == 'S':
                image[i][j] = '|'
            elif image[i][j] == '^':
                if image[i-1][j] == '|':
                    counter += 1
                image[i][j-1] = '|'
                image[i][j+1] = '|'
            elif image[i-1][j] == '|' and image[i][j] != '^':
                image[i][j] = '|'
    # for i in image:
    #     print(i)
    print(counter)