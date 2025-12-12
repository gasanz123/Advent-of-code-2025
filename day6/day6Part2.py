nums = []
maxLineLength = 0

with open("input.txt", 'r') as f:
    for lines in f:
        line = lines.rstrip()   
        line = list(filter(None, line))
        lineLength = len(line)
        if(lineLength > maxLineLength):
            maxLineLength = lineLength
        #print(line)  
        nums.append(line)
        #summed.append(0)
    #print(maxLineLength)
    summed = []
    numbers = []
    multiplier = []
    for i in range(0,maxLineLength):
        summed.append(0)
        numbers.append(0)
    for column in range(maxLineLength-1,-1,-1): # for all columns
        for row in range(0,len(nums)): # for all rows
            #print(column,row)
            if(column < len(nums[row]) and row < len(nums) and nums[row][column] != ' ' and nums[row][column] != '+' and nums[row][column] != '*'):
                if(nums[len(nums)-1][column//len(nums)*len(nums)] == '*'): # if symbol at the end of a column says multiply
                    # if(summed[column] == 0): #if it is zero
                    #     summed[column] = 1 #set to one                    
                    if(row == 0 and nums[row+1][column] != ' ' and nums[row+2][column] != ' ' and nums[row+3][column] != ' '):
                        summed[column] += (1000 * int(nums[row][column]))
                    elif(row == 1 and nums[row+1][column] != ' ' and nums[row+2][column] != ' ' or (nums[row-1][column] == ' ' and nums[row+1][column] != ' ' and nums[row+2][column] != ' ' and nums[row+3][column] == ' ')):
                        summed[column] += (100 * int(nums[row][column]))
                    elif(row == 2 and nums[row+1][column] != ' ' or ( nums[row-1][column] == ' ' and nums[row+1][column] != ' ' and nums[row+2][column] == ' ')):
                        summed[column] += (10*int(nums[row][column])) # multiply each column value
                    elif(row == 3 or (nums[row+1][column] == ' ') or (nums[row-1][column] == ' ')):
                        summed[column] += (int(nums[row][column]))
                    # if(row == len(nums) - 2):
                    #     summed[column] *= numbers[column]
                    #     print(summed[column])
                elif(nums[len(nums)-1][column//len(nums)*len(nums)] == '+'): # if symbol says add
                    if(row == 0 and nums[row+1][column] != ' ' and nums[row+2][column] != ' ' and nums[row+3][column] != ' '):
                        summed[column] += (1000 * int(nums[row][column]))
                    elif(row == 1 and nums[row+1][column] != ' ' and nums[row+2][column] != ' ' or (nums[row-1][column] == ' ' and nums[row+1][column] != ' ' and nums[row+2][column] != ' ' and nums[row+3][column] == ' ')):
                        summed[column] += (100 * int(nums[row][column]))
                    elif(row == 2 and nums[row+1][column] != ' ' or (nums[row-1][column] == ' ' and nums[row+1][column] != ' ' and nums[row+2][column] == ' ')):
                        summed[column] += (10*int(nums[row][column])) # add each column value
                    elif(row == 3 or (nums[row+1][column] == ' ') or (nums[row-1][column] == ' ')):
                        summed[column] += (int(nums[row][column]))
                    #print(column,row)
                #print(nums[row][column],summed[column])
                #print(summed[column])           
#print(summed)
#reversed = summed[::-1]
currentSum = 0
currentProd = 1
total = 0
for i in range(len(summed)-1,-1,-1):
    if(nums[len(nums)-1][i//len(nums)*len(nums)] == '+'):
        currentSum += summed[i]
        if(i % 4 == 0):
            total += currentSum
            #print(total)
            currentSum = 0
    elif(nums[len(nums)-1][i//len(nums)*len(nums)] == '*' and summed[i] != 0):
        currentProd *= summed[i]
        if(i % 4 == 0):
            total += currentProd
            #print(total)
            currentProd = 1
print(total)



# 123 328  51 64 
#  45 64  387 23 
#   6 98  215 314
# *   +   *   + 