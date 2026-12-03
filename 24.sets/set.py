fruits = {"apple", "pear"}
fruits.add("mango")
fruits.add("apple")
print(fruits)  # Contains apple, pear, and mango

# EMPTY SET 
v=set()
print(type(v))

# UPDATE

color={"red","blue","lavendar"}
color.update(["apple"])
print(color)

# BOOLEAN VALUE
v=set()
print(bool(v))

# pop
s={"red","blue","lavendar","black"}
s.pop()
print(s)

# clear
s={"red","blue","lavendar","black"}
s.clear()
print(s)

# discard
s={"red","blue","lavendar","black"}
s.discard("red")
print(s)

# remove

s={"red","blue","lavendar","black"}
s.remove()
print(s)