# ## COUNT    
# numbers =[2,3,5,5]
# result=numbers.count(5)
# print(result)

# ## sort()
# numbers = [4, 2, 9, 1]
# numbers.sort(reverse=True)
# print(numbers)

# ## reverse 
# numbers =[8,7,8,67,50]
# numbers.reverse()
# print(numbers)




# ==========================
                                #   SHALLOW COPY 
import copy

a = [[1, 2], [3, 4]]

b = copy.copy(a)

b[0][0] = 100

print("Original:", a)
print("Copied:", b)


# =====================================


# import copy

# a = [[1, 2], [3, 4]]

# b = copy.deepcopy(a)

# b[0][0] = 100

# print("Original:", a)
# print("Copied:", b)


a = "PYTHON"

print(a[0:-2])