sum = 0
niz = ""
counter = 0
numOfLines = 0
with open("inputOneLine.txt", 'r') as f:
    for i in f:
        line = list(i.strip()) #preberem vrstico in odstranim newline
        #numOfLines += 1
        manjkajoci = 12
        #IsWereChosen = False
        iStart = 0
        chosenIs = []
   
        #mogoce zadostuje zanka ki preveri ce je naslednje stevilo manjse od prejsnjega in je do konca se dovolj stevil in v tem primeru lahko izpustim manjse stevilo
        #prva bi morala biti najvecja mozna ampak ne bo vedno prava ker je lahko na koncu
        start = max(line[:-11]) #najdem najvecje stevilo v vrstici
        iStart = line[:-11].index(start) #shranim lokacijo tega stevila
        #if(iStart < len(line) - 12):
        manjkajoci -= 1
            #IsWereChosen = True
        # else:
        #     start = line[0]
        #     iStart = 0
        #     if start == max(line[:-12]):
        #         IsWereChosen = True
        #         manjkajoci -= 1
        #print(start,iStart)

        # poskusi najti genericnega naslednika
        iCurrent = iStart
        for j in range(0,12):
            if(iCurrent+1 < len(line)):
                nextOne = max(line[iCurrent+1:])
                iNextOne = line[iCurrent+1:].index(nextOne) + iCurrent + 1
                if(iNextOne + manjkajoci <= len(line) and manjkajoci > 0):
                    manjkajoci -= 1
                    #IsWereChosen = True
                    start += nextOne
                    chosenIs.append(iNextOne)
                    iCurrent = iNextOne

       
        for j in range(iCurrent+1,len(line)):
            if (j < len(line)-1 and line[j] >= line[j+1] and manjkajoci > 1) or (manjkajoci == len(line) - j and manjkajoci > 0):
                #if((IsWereChosen and j not in chosenIs) or not IsWereChosen):
                niz += line[j]
                manjkajoci -= 1
        #if(IsWereChosen):
        stevilo = start + niz
        # else:
        #     stevilo = niz

        print(stevilo)
        #counter += 1
        #print(counter)
        sum += int(stevilo)
        niz = ""
        chosenIs = []

#print(sum) #izpisem vsoto
#print(counter,numOfLines)

#3121910778619
#3121910778619

#163422313674709

#4346343235149456543445233353534244533333333343433259333326337334334333438332533343452433223352443324
#998555443324

#2323233732423333335633333322134234324554233323746324333322454233432477323332532436412434167322334333
#777773234333

# 987654321111111
# 811111111111119
# 234234234234278
# 818181911112111

#987654321111
#811111111119
#434234234278
#888911112111

# for j in range(iStart+1,iStart+12):
#                     following += line[j] #naslednje bo nadaljevanje od ostalega dela vrstice

