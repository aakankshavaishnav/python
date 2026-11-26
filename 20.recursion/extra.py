# def answer(n):
#     if n == 0:
#         return 1

#     n + answer(n - 1)

# print(answer(3))
# # \============
# def answer(n):
#     if n == 0:
#         return 0

#     return n + answer(n - 1)

# print(answer(3))


def count_down(n):
    if n==0:
        print("done")
        return 
    print(n)
    count_down(n-1)
print(count_down(3))    


def count_up(n):
    if n==0:
        print("done")
        return
    count_up(n-1)
    print(n)
count_up(4)    


