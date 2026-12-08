# person = dict(name="Arun", age=19)
# print(person)
# person["email"]="coco@gmail.com"
# print(person)

# person.update(course="python")
# print(person)


# # =================
# person = dict(name="Arun", age=19)

# person["email"] = "coco@gmail.com"
# person.update(course="python")

# print(person["email"])
# print(person["course"])

# =============
# person={1:"hello",True:"hey",False:"hi","greeting":"morning"}
# print(person)


# # updates 
# students ={"name": "coco","grades":46,"courses":"python"}
# students.update({"rank":4})
# print(students)

# # ADDING ANF REMOVING
# stdns={"name": "coco","grades":46,"courses":"python"}
# stdns.pop("courses")
# print(stdns)


# stdns={"name": "coco","grades":46,"courses":"python"}
# stdns.popitem()
# print(stdns)

# # TRAVERSING DICTIONARIES
# color={"red":6,"blue":7,"yellow":56}
# for key in color:
#     print(key)

#     #second 
# color={"red":6,"blue":7,"yellow":56}
# for key ,values in color.items():
#     print(key,values)
# # third    # 

# color={"red":6,"blue":7,"yellow":56}
# for values in color:
#     if ("red" in color):
#         print("found")

# ques
# n=int(input("enter n : "))
# dict={}
# count=0
# for i in range(n):
#     k=input("friuts: ")
#     dict[k]=dict.get(k,0)+1
# print(dict)    


words = ["batman", "superman"]

count = {}

for word in words:
    for i in word:
        if i in count:
            count[i] += 1
        else:
            count[i] = 1

print(count)

# a-z
dict={}
for i in dict:
    
   