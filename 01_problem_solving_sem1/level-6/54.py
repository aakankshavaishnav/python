# Q54. Minimum in Array

arr=[12,34,56]
total=arr[0]
for elements in arr:
    if elements < total:
        total = elements
print(total)