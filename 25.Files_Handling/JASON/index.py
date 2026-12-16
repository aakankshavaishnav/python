import json
# with open ("student.json","r") as file:
#     student=json.load(file)

# print(student['name'])
# print(student['age'])


info={'name':'neha','marks':89,'passed':True}
with open('student.json',"w") as file:
    json.dump(info ,file,indent=4,ensure_ascii=False)
