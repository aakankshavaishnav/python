# Define a function named welcome that prints Welcome to Python. Call it three times.
def welcome():
    print("welcome to python")

welcome()  

# Define greet(name) that prints a greeting using the given name.
def greet(name):
    print("hello",name)

greet("moto")   

# Define show_number(number) that prints the number passed to it.
def show_number(number):
    print(number)

show_number(23)    

# Define square(number) that returns the square of a number.
def sqaure(number):
    result=number*number
    print(result)
sqaure(5)

# Define is_even(number) that returns True if the number is even and False otherwise.
def is_even(num):
    result=num%2==0
    print(result)

is_even(4)    

# Define get_full_name(first_name, last_name) that returns the full name.
def get_full_name(first_name,last_name):
#    first_name="rashi"
#    last_name="coco"
   return first_name+last_name

print(get_full_name("rashi","coco"))   


# def counter_fun(count):
#     count=count+1

#     if (count==7):
#         return count
#     counter_fun(count)
# print(counter_fun(1))

# Define introduce(name, city="Pune") and test it with and without a city argument.
def introduce(name,city="pune"):
    print(name,city)

introduce("coco")

# Define subtract(a, b) and show how changing positional argument order changes the result.
def substract():
    a=10
    b=3
    total=a-b
    return total
print(substract())

# Define get_min_max(a, b) that returns both the smaller and larger values.
def get_min_max(a,b):
    if a>b:
        print("a is larger")
    else:
        print("b is larger")    
get_min_max(10,34)        

