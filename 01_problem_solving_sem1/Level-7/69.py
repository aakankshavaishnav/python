# Q69. Second Largest Element
array = [1, 2, 3, 4, 5]
# for elements in array:
#     if elements == max(array):
#         array.remove(elements)
#         print(max(array))


largest=0
sl=0
for elements in array:
    if elements >largest:
        sl=largest
        largest=elements
print(sl)    