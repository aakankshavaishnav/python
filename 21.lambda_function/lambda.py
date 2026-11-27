add =lambda a : "even" if a>10 else "odd"
print(add(20))

n =lambda b:"positive" if b>0 else "nagative" if b==0 else "zero"
print(n(20)) 

m=lambda c: c*c 
print(m(8))

words =["apple","litchi","banana6"]
result=sorted(words,key=lambda words: len(words[-1]))

print(result)