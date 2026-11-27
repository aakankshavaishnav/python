# message = "global"

# def outer():
#     # global message
#     message =  "enclosing"
#     print(message)

#     def inner():
#         nonlocal message
#         # global message
#         message = message+"added"
#         print(message)

#     inner()

# outer()
# print(message)


# score = 0

# def add_point():
#     global score
#     score = score + 1

# add_point()
# add_point()
# print(score)


# def outer ():
#     age=90
#     print(age)
#     # return age 

# data =outer ()
# print(data)


# def make_counter():
#     count = 0

#     def counter():
#         nonlocal count
#         count += 1
#         return count

#     return counter


# counter = make_counter()
# print(counter())
# print(counter())
# print(counter())

# # def qs():
# #     name="qyes"
    
count =1
def make ():
    count=0
    def inn():
        global count
        count +=1
        return count
    return inn 

counter=make()
print(counter())   


def cal(a):
    def add (b):
        return a+b
    return add 
m=cal(67)
print(m(78))





