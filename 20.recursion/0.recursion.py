# def count_fun(count):
#     count = count + 1
#     if count == 5:
#         return count
#     return count_fun(count)

# print(count_fun(1))
# # ====================


def factorial(num):
    if num ==1:
        return 1
    return num*factorial(num-1)
print(factorial(5))

# # =============
# n = int(input('enter number'))
# def factorial(num):
#     if  num == 1 or num == 0:
#         return 1
#     else:
#         return (num * factorial(num-1))

# print(factorial(n))


def show(n):
    if n == 0:
        print("Stop")
        return

    print(n)
    show(n - 1)
    print(n)

show(2)

# def total(n):
#     if n == 0:
#         return 0

#     return n + total(n - 1)

# print(total(5))  # Output: 15 (5 + 4 + 3 + 2 + 1 + 0)

# def count(n):
#     if n == 0:
#         return

#     count(n + 1)

# print(count(5))



