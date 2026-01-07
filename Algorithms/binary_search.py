import time
start = time.time()
target = 5
sortedarray = [0, 2, 5, 6, 9, 14, 17, 23, 28, 30]
half = int(len(sortedarray)/2)
mid = sortedarray[half]
leftarray = sortedarray[:mid]
rightarray = sortedarray[mid:]
if mid == target:
    print(f'target found in middle')
elif mid > target:
    for i in leftarray:
        if i == target:
            print(f'target found in left half')
else:
    for i in rightarray:
        if i == target:
            print(f'target found in right half')
end = time.time()
print(f'elapsed time: {end-start}')

#not right yet