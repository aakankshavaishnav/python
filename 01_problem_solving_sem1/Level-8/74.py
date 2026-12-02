# Q74. Intersection of Two Arrays (Common Elements)

array=[1,2,3,4,5,6]
new_array=[4,5,6,7,8]
intersection=[]
for i in array:
    if i in new_array:
        intersection.append(i)
print(intersection)