# ques1
dict={"name":"asha", "age":23}
print(dict)

# ques-2
dict={'name': 'Ravi', 'city': 'Pune'}
print(dict["city"])

# ques-3
dict={'item': 'pen', 'price': 10}
dict["price"] = 15
print(dict)

# ques-4
dict={"name":"coco"}
dict.update({"course":"python"})
print(dict)

# ques=5
color={'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
del color["green"]
print(color)

# que=6
# subject={'Math': 90, 'Science': 85, 'English': 88}
# print(subject["math"])

# ques=7
info={'name': 'Arun', 'age': 20}
if ("city" in info ):
    print("found")
else:
    print("unkonwn")

# ques=8
price={'book': 120, 'pen': 15, 'bag': 500}
res=sum(price.values())
print(res)

# ques=9
dict1={"a":1,"b":2}
dict2={"b":5,"c":6}
