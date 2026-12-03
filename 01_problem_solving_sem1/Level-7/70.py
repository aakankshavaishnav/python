# Q70. Second Smallest Element
array=[1,2,3,4,5]
# smallest=0
# sm=0
# for elements in array:
#     if elements <smallest:
#         smallest=sm
#         smallest=elements

# print(sm)

for elements in array:
    if elements == min(array):
        array.remove(elements)
        print(min(array))
