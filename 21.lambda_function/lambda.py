add =lambda a : "even" if a>10 else "odd"
print(add(20))

n =lambda b:"positive" if b>0 else "nagative" if b==0 else "zero"
print(n(20)) 

m=lambda c: c*c 
print(m(8))

words = ["apple", "banana","kiwi",  "fig"]
result=sorted(words,key=lambda words: len(words[-1]))

print(result)

color=["pink","blue","lavendar","peach"]
result=sorted(
    color,
    key=lambda word:(word[-1]),
    reverse=True
)
print(result)

word = "education"

result = filter(lambda ch: ch in "aeiou", word)

print("".join(result))
