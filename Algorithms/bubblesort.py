import time 
start = time.time()
searcharray = [0, 23, 5, 30, 17, 9, 14, 28, 2, 6]
print(f'original array: {searcharray}')
if len(searcharray) %2 != 0:
    print('cant be halved')
    pass
else: 
    arrayleft= (searcharray[:int(len(searcharray)/2)])
    arrayright = (searcharray[int(len(searcharray)/2):])
count1 = 0
for i in range(len(arrayleft)-1):
    for i in range(0, len(arrayleft)-i - 1):
        if arrayleft[i] > arrayleft[i+1]:
            arrayleft[i], arrayleft[i+1] = arrayleft[i+1], arrayleft[i]
for i in range(len(arrayright)-1):
    for i in range(0, len(arrayright)-i - 1):
        if arrayright[i] > arrayright[i+1]:
            arrayright[i], arrayright[i+1] = arrayright[i+1], arrayright[i]       
searcharray2 = arrayleft + arrayright
for i in range(len(searcharray2)):
    for i in range(0, len(searcharray2)-i-1):
        if searcharray2[i] > searcharray2[i+1]:
            searcharray2[i], searcharray2[i+1] = searcharray2[i+1], searcharray2[i]
print(f'sorted array: {searcharray2}')
end = time.time()
print(f'elapsed time: {end-start}')