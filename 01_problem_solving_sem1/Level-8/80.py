# Q80. Separate Even and Odd into Two Arrays
arr=[1,2,3,4,5]
even=[]
odd=[]
for i in arr:
    if arr %2==0:
        even.append(arr[i])
        print(even)
    else:
        odd.append(arr[i])
        print(odd)
    # print(arr)    

