nums = []

with open("input.txt", 'r') as f:
    for row in f:
        line = row.strip().split(" ")      
        line = list(filter(None, line))
        nums.append(line)
        #summed.append(0)
    #print(inputed)
    summed = []
    for i in range(0,len(nums[0])):
        summed.append(0)
    for column in range(0,len(nums[0])): # for all columns
        for row in range(0,len(nums)-1): # for all rows
            #print(column,row)
            if(nums[len(nums)-1][column] == '*'): # if symbol at the end of a column says multiply
                if(summed[column] == 0): #if it is zero
                    summed[column] = 1 #set to one
                summed[column] *= (int(nums[row][column])) # multiply each column value
            elif(nums[len(nums)-1][column] == '+'): # if symbol says add
                summed[column] += (int(nums[row][column])) # add each column value
                #print(column,row)
            #print(nums[len(nums)-1][column],summed[column])
    print(sum(summed))           


# 123 328  51 64 
#  45 64  387 23 
#   6 98  215 314
# *   +   *   + 