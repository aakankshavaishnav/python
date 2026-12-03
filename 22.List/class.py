# # ## COUNT    
# numbers =[2,3,5,5]
# result=numbers.count(5)
# print(result)

# # ## sort()
# numbers = [4, 2, 9, 1]
# numbers.sort(reverse=True)
# print(numbers)

# # ## reverse 
# numbers =[8,7,8,67,50]
# numbers.reverse()
# print(numbers)




# ==========================
                                #   SHALLOW COPY 
# import copy

# a = [[1, 2], [3, 4]]

# b = copy.copy(a)

# b[0][0] = 100

# print("Original:", a)
# print("Copied:", b)


# # =====================================


# import copy

# a = [[1, 2], [3, 4]]

# b = copy.deepcopy(a)

# b[0][0] = 100

# print("Original:", a)
# print("Copied:", b)

# --------------------
# a = "PYTHON"

# print(a[0:-2])



# #MATRIXES


# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for row in matrix:
#     for value in row:
#         print(value ,end=" ")
#     print()    

# # average of each row
# lst=[
#     [10,25,30],
#     [40,56,60],
#     [73,80,97]  
# ] 
# for row in lst:
#     for value in row:
#       value = sum(row) / len(row)
#       print(value ,end=" ") 
#     print()  

## average of each column
# lst=[[
#    [10, 40, 73],
#    [25, 56, 80],
#    [30, 60, 97]
# ]]
# for i in range(len(lst[0])):
#     column_sum = 0
#     for j in range(len(lst)):
#         column_sum += lst[j][i]
#     column_average = column_sum / len(lst)
#     print(column_average, end=" ")

# # up and down 
# changing row to columnc
# lst = [
#     [10, 25, 30],
#     [40, 56, 60],
#     [73, 80, 97]    
# ]

# for i in range(len(lst[0])):
#     for j in range(len(lst)):
#         print(lst[j][i], end=" ")
#     print() 


# lst = [
#     [10, 25, 30],
#     [40, 56, 60],
#     [73, 80, 97]    
# ]

# marks = [
#     [10,40,50],
#     [50,60,70],
#     [80,90,100]
# ]

# # print("avg of line 1", (marks[0][0]+marks[0][1]+marks[0][2])/3)
# # print("avg of line 2", (marks[1][0]+marks[1][1]+marks[1][2])/3)
# # print("avg of line 3", (marks[2][0]+marks[2][1]+marks[2][2])/3)
# for i in range(len(marks)):
#     for j in range(len(marks[i])):
#         print(marks[i][j],end=" ")
#     print()


# # reversing the even matrix 
# lst = [

#     [10, 25, 30],   
#     [40, 56, 60],
#     [73, 80, 97 ]
# ]
# if j % 2 == 0:
#     for i in range(len(lst)-1, -1, -1):
#             print(lst[i][j], end=" ")
#     else:
#         for i in range(len(lst)):
#             print(lst[i][j], end=" ")
# print() 
# for i in range(len(lst)):
#     if i%2==0:
#         lst[i].reverse()
#     for j in range(len[lst[i]]):
#         print(lst[i][j],end=" ")
#     print()

# for i in range(len(lst)):
#     if i % 2 == 0:
#         lst[i].reverse()
#     for j in range(len(lst[i])):
#         print(lst[i][j], end=" ")
#     print()


# reversing the  even columns of the matrix
# for j in range(len(lst[0])):
#     if j % 2 == 0:
#         for i in range(len(lst)-1, -1, -1):
#             print(lst[i][j], end=" ")
#     else:
#         for i in range(len(lst)):
#             print(lst[i][j], end=" ")
#     print()

# for j in range (len(lst[0])):
#     if j %2 !=0:
#         for i in range(len(lst))    


# revesring the odd column of matrixs
lst = [

    [1, 2, 3],   
    [4, 5, 6],
    [7, 8, 9 ]
]
for i in range(len(lst[0])):
    if i% 2!= 0:
        for j in range(len(lst)-1, -1, -1):
            print(lst[j][i])
    else:
        for j in range(len(lst)):
            print(lst[j][i] )
    # print()

# for i in range(len(lst[0])):
#     if j% 2 == 0:
#         for j in range(len(lst)-1, -1, -1):
#             print(lst[j][i], end=" ")
#     else:6
#         for j in range(len(lst)):
#             print(lst[j][i], end=" ")
#     print()    