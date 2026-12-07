# ques 1
s={1,2,3,4,5}
print(3 in s)
# ques 2
s={1,2,3,2,4,3}
print(s)

# ques 3
s={2,3,4}
s.update([5])
print(s)

# ques 4
s={20,3,40,50,60}
if (3 in s):
    s.remove(3)
    print(s)

# ques 5
color={"red","green","red","yellow"}
print(len(color))

# ques 6
set1={1,2,3}
set2={4,2,1}
print(set1|set2)

# ques 7
a={2,3,4}
b={3,4,5}
print(a&b)

# ques 8
a={1,2,3,4}
b={3,4,5}
print(a-b)

#  9
a={1,2,3,4}
b={3,4,5,6}
print(a.symmetric_difference(b))

# ques 10
s={5,10,15,20}
s.remove(5)
s.discard(30)
print(s)

# ques=11
s={101,102,103,104}
w={103,104,105,106}
print(s|w)

# ques12
a={1,2,3,4}
b={3,4,5,6}

print(a-b)
print(b-a)


# ques13
a={"asha","ben","dev"}
b={"ben","cara","dev","eli"}

print(len(a|b))


# ques14
a={"python","SQL","git"}
b={"python","git","HTML"}

print(a-b)

# ques15
a={1,2,3,4}
b={2,3,5}
c={3,4,6}

res= (a&b)|(b&c)|(c&a)

final =res-(a&b&c)

print(final)