# # Q=1 Local variable city
# def show_city():
#     city = "Bilaspur"
#     print("City:", city)

# show_city()


# # Q=2 Global variable school
# school = "ABC School"

# def show_school():
#     print("School:", school)

# show_school()


# # Q=3 Variable inside if block
# if True:
#     name = "Rashi"

# print("Name:", name)


# # Q=4 Variable inside for loop
# for i in range(1, 6):
#     print(i)

# print("Last value:", i)


# # Q=5 Difference between scope and lifetime


# def example():
#     age = 20
#     print("Age:", age)

# example()






# ===================================
# Q=11 Use nonlocal to create a counter

def outer():
    count = 0

    def inner():
        nonlocal count
        count = count + 1
        return count

    return inner

counter = outer()

print(counter())
print(counter())
print(counter())


# Q=12 Predict the output

x = 1

def outer():
    x = 2

    def inner():
        x = 3
        print(x)

    inner()
    print(x)

outer()
print(x)




def outer_function():
    name = "Rashi"

    def inner_function():
        print("Name:", name)

    return inner_function

my_function = outer_function()
my_function()




# my_list = [1, 2, 3]
# my_string = "Hello"
# total_sum = 100

# print(my_list)
# print(my_string)
# print(total_sum)

