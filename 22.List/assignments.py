# 1. First and Last Item
list=[1,2,3,4]
f=list[0]
print(f)


# 2. Find an Item by Position
lst=["red","blue","green","yellow"]
print(lst[3])

# 3. Access from the End
lst=["red","blue","green","yellow"]
print(lst[-2])

# 4. Update a List Item
lst=["red","blue","green","yellow"]
lst[3]="purple"
print(lst)


# 5. Get the First Three Items
lst=["red","blue","green","yellow"]
print(lst[:3])

# 6. Get Items from the Middle to the End
lst=["red","blue","green","yellow"]
print(lst[2:4])


# 7. Pick Every Second Number

lst=["red","blue","green","yellow"]
print(lst[0:4:2])


# 8. Reverse a List with Slicing
lst=["p","y","t","h","o"]
print(lst[::-1])

# 9. Add a New Item
lst=[3,4,5]
lst.append(9)
print(lst)

# 10. Add Several Items
lst==[4,5,6]
lst2=[5,7,8]
lst.extend(lst2)
print(lst)

# 11. Count a Value
lst=[3,4,6,3,3,4,]
print(lst.count(3))

# 12. Sort Numbers
lst=[3,4,7,6,3,2]
lst.sort()
print(lst)


# 13. Read a Nested List
m=[
    [2,3,4],
    [5,6,7]
]
print(m[1][0])

# 14. Sum Each Matrix Row

r, c = map(int, input().split())

a = []
b = []

for i in range(r):
    a.append(list(map(int, input().split())))

for i in range(r):
    b.append(list(map(int, input().split())))

for i in range(r):
    for j in range(c):
        print(a[i][j] + b[i][j], end=" ")
    print()


# 15qy


r, c = map(int, input().split())

lst = []

for i in range(r):
    lst.append(list(map(int, input().split())))

for i in range(r):
    print(sum(lst[i]))
