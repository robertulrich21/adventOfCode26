
f = open("./input", "r")

data = list(map(lambda x : int(x.strip()) ,f.readlines()))
f.close()

countIds={}

for i in data:
    if i in countIds.keys():
        countIds[i] = countIds[i]+1
    else:
        countIds[i] = 1


sortedIds=[]
print(countIds)
for i in range(len(countIds.keys())):
    biggestInd = list(countIds.keys())[0]
    
    for f in countIds.keys():
        if countIds[f] > countIds[biggestInd]:
            biggestInd = f
    sortedIds.insert(0,biggestInd)
    countIds.pop(biggestInd)

print(sortedIds)
sortedIds.reverse()
print(sortedIds)
summ=1
for i in range(3):
    summ = summ * sortedIds[i] 

print(summ)
