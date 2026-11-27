# // 1. Add Two Numbers
add =lambda a,b: a+b
print(add(10,20))

# 2. Find the Square
square =lambda a: a*a
print(square(5))

# 3. Find the Cube
cube =lambda a: a**3
print(cube(2))

# 4. Check Even or Odd
check =lambda a: "even" if a%2==0 else "odd"
print(check(2))

# 5. Find the Greater Number
greatest_number=lambda a,b: a if a>b else b
print(greatest_number(2,4))

# 6. Convert Celsius to Fahrenheit
convert = lambda c: (c * 9/5) + 32

print(convert(30))

# 7. Calculate the Length of a String
length =lambda a:len(a)
print(length("python"))

# 8. Convert a String to Uppercase
uppercase=lambda a:a.upper()
print(uppercase("hello"))

# 9. Find the Last Character
last_character=lambda a:a[-1]
print(last_character("coding"))

# 10. Calculate the Final Price
final_price=lambda a,discsount: a-(a*(discsount/100))
print(final_price(1000,10))

