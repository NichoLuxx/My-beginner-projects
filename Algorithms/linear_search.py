import time
start = time.time()
searcharray = [0, 23, 5, 30, 17, 9, 14, 28, 2, 6]
target = 23
count = 1
for i in searcharray:
        if i == target:
            print(f'target: {target}, found at index:{count}')
        else:
            count+=1
            continue
end = time.time()
print(f'elapsed time: {end-start}')
