# Q77. Count Elements Greater than Average
arr = [1, 2, 3, 4, 5]

total = 0
count = 0

for i in arr:
    total += i

avg = total / len(arr)

for i in arr:
    if i > avg:
        count += 1

print(count)