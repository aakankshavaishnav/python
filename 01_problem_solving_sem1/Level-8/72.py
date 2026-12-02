# Q72. Remove Duplicates

arry=[1,2,3,4,4,7,7,7,7]
new_array=[]    
for i in arry:
    if i not in new_array:
        new_array.append(i)
print(new_array)