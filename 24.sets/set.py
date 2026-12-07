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
s.remove("red")
print(s)

# union
A={1,2,3,4}
B={3,4,5}
print(A | B)
print(A.union(B))


# interection
A={1,2,3,4}
B={3,4,5}
print(A & B)
print(A.intersection(B))

