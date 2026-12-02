# Q76. Rotate Array Left by 1
array=[1, 2, 3, 4] 
lst=array[0]
for i in range(len(array)-1):
    array[i]=array[i+1]
array[-1]=lst
print(array)