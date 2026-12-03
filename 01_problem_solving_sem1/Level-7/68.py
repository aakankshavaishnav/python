# Q68. Check if Array is Sorted (Increasing)
array = [1, 2, 3, 4, 5]
is_sorted = all(array[i] <= array[i + 1]
                 for i in range(len(array) - 1))
if is_sorted:
    print("sorted")                

# another way 
arr = [1, 2, 3, 6, 5]

if arr == sorted(arr):
    print("Sorted")
else:
    print("Not sorted")
