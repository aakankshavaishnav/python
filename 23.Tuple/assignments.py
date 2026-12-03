# Problem Statement: Create a tuple containing the numbers 4, 7, and 9, then print the tuple. Input: No input. Output:

t=(9,4,7)
print(t)

# Problem Statement: Given a tuple of four colors, print its first and last elements. Input: ("red", "blue", "green", "yellow") Output:

t=("red","blue","green","yellow")
print(t[0],t[3])

# q=3
t=(1,2,3,4,5)
print(len(t))

# q=4
friuts=("apple","grapes","pear")
print("apple" in friuts)

# q=5
numbers=(2,4,6,8,10,12)
print(numbers[1:4])

# q=6
add1=(1,2,3)
add2=(4,5,6)
result=add1+add2
print(result)

# q=7
t=("ha" ,"ha")
# r=t*3
print(t*3)

# q=8
numbers=(2,3,4,2,3,2)
print(numbers.count(2))

# q=9
sums=(2,3,4,5,6)
print(max(sums))
print(min(sums))
print(sum(sums))

# q=10
unpack=("rashi",27,"pune")
print(unpack[0])

# q=11
reverse=(2,3,4,10,45)
print(reverse[::-1])

# q=12
lst= (10, 20, 30, 40, 50) 
print(lst[0])
print(lst[1:4])
print(lst[4])

# .using asterisk
lst=(4,5,6,7,8)
first,*middle,last=lst
print(lst) 

# q=13
t=(8,4,6,4,2)
value=4
print(t.index(value))

# q=14
t=(5,10,20,15)
new=t+(25,)
print(new)

# q=15

a=3
b=6
a,b=b,a
print(a,b)