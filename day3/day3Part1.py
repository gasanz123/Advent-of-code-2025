sum = 0
with open("input.txt", 'r') as f:
    for i in f:
        line = list(i.strip()) #preberem vrstico in odstranim newline
        start = max(line) #najdem najvecje stevilo v vrstici
        iStart = line.index(start) #shranim lokacijo tega stevila
        while(True):
            if(iStart+1 < len(line)): #ce je naslednje stevilo pozicionirano pred koncem vrstice
                following = max(line[iStart+1:]) #naslednje bo maksimum od ostalega dela vrstice
                break #ce ga najdem sem koncal
            else:
                start = max(line[:-1]) #ce ne poiscem maksimum med zacetkom in predzadnjim stevilom
                iStart = line.index(start) #lokacijo zacetnega shranim
        merged = start + following # zdruzim zacetno z ostankom stevil
        #print(merged)
        sum += int(merged) # vsoti pristejem izlusceno stevilo
print(sum) #izpisem vsoto
