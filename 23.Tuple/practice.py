# Create a tuple containing five numbers and print it.
t=(12,13,14,15,16)
print(t)

# Create a tuple containing your name, age, and city. Print each value using indexing.
student= ("rashi", 20, 85)

name, age, marks = student

print(name)   
print(age)    
print(marks)  

# Create a tuple of six fruits. Print the first, third, and last elements.
friuts=("apple","banana","peach","berry","litchi")
print(friuts[0:6:3])

# Create a tuple of numbers from 1 to 10. Print the elements from index 2 to index 6 using slicing.
t=(1,2,3,4,5,6,7,8,9,10)
print(t[1:7])

# Reverse a tuple using slicing.
reverse=("rashi","gayatri","yatra","gay","pay")
print(reverse[::-1])

# Join two tuples using the + operator.
t=[3,4,5,6]
y=[8,6,4]
b=t+y
print(b)

# Repeat a tuple three times using the * operator.
t=[2,3,4]
y=t*3
print(y)


# Check whether the number 50 exists in a given tuple.
t=(3,4,50,60,74)
print(50 in t)


# Count how many times the number 10 appears in a tuple.
t=(2,3,4,5,5,5,5)
print(t.count(5))

# Find the smallest, largest, and total of all numbers in a tuple.
t=(3,4,5,6,7)
print(max(t))
print(min(t))
print(len(t))

# Use a for loop to print every element of a tuple.
t=(2,3,4,5,6)
for i in t:
    print(i)

# Create a tuple with one element and check its data type.
t=("rashi",45,57)
print(type(t[2]))
print(type(t[0]))


# Try to change an element in a tuple. Observe the error and explain why it occurs.


# Unpack a tuple containing a person's name, age, and marks into three variables
t=("rashi",76,57)
print(t[0])
# Swap two variables using tuple unpacking.

a=39
b=36
a,b=b,a
print(a,b)
