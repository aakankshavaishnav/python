# # 2. Accessing Elements: Indexing
fruits = ["apple", "banana", "mango", "orange"]

print(fruits[0])  # apple
print(fruits[1])  # banana
print(fruits[3])  # orange

##3. Updating Elements
colors = ["red", "blue", "green"]

colors[1] = "yellow"

print(colors)
# ['red', 'yellow', 'green']

## 4. Traversing a List
numbers = [1, 2, 3, 4, 5]
for number in numbers:
    print(number)

##     5. Adding Elements
# 1.APPENDING ELEMENTS
numbers=[3,4,5]
numbers.append(8)
print(numbers)

## 2.extending a listextend()
numbers=[8,6,5]
numbers.extend([545])
print(numbers)

## append() adds its argument as a single element.
 ## extend() adds the elements from its argument one by one.

# 6. Removing Elements
numbers=[9,56,87]
numbers.remove(56)
print(numbers)

## pop()pop()
 ## Removes and returns an element.

value=[4,67,54]
value.pop(2)
print(value)

##delete an element from a list using the del statement.
numbers=[4,5,6,9]
del numbers[:-1]
print(numbers)

# clear()
numbers=[4,5,6,9]
numbers.clear()
print(numbers)
