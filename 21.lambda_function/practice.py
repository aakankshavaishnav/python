# Create a lambda function to multiply two numbers.
multiply= lambda a,b:a*b
print(multiply(9,2))

# Create a lambda function to calculate the cube of a number.
cube=lambda a:a**3
print(cube(3))

# Create a lambda function to check whether a number is positive or negative.
check=lambda a,b:"positive" if a>b else "nagative"
print(check(8,10))

# Create a lambda function to find the smaller of two numbers.
smalller_number=lambda a,b:"smaller" if a>b else "bigger"
print(smalller_number(3,4))

# Create a lambda function to calculate the area of a rectangle.
area_rectangle=lambda a,b:2*(a+b)
print(area_rectangle(9,6))

# Create a lambda function to convert a string into lowercase.
# lowercase=lambda a:


# Create a lambda function to check whether a character is a vowel.
# Use map() and lambda to convert every character of "coding" into uppercase.

# Use filter() and lambda to extract vowels from "programming".
extract ="apple"
result=filter(lambda ch:ch in "aeiou",extract)
print("".join(result))