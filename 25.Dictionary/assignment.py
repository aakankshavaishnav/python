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
for key,values in subject:
    print(key,values)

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

dict1.update(dict2)
print(dict1)

# ques10
dict=["apple","pear","mango","peae","apple"]
count={}
for i in dict:
    count[i]=dict.count(i)

print(count)    


# ques11
dict={'Asha': 82, 'Ravi': 95, 'Mina': 88}
highest=dict["Asha"]
name=""
for key,value in dict.items():
    if value>highest:
        highest=value
        name=key
print(name,highest)        

# ques 12

dict={'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
print(dict["Ravi"]["Science"])

# ques13
dict={"asha":101,"ravi":232,"vish":676}
for i,j in dict.items():
    print([j,i])

# ques-14
hell={'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
for item, price in hell.items():
    if price >= 60:
        print(item)

# ques-15
dict1={}
dict={'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
for key,value in dict.items():
    for i in value :
        if i not in dict1:
            dict1[i]=[]
        dict1[i].append(key)

for key, value in sorted(dict1.items()):
    print(f"{key}: {",".join(value)} ")     

