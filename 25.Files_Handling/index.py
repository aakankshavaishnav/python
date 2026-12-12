# # # file = open("files/demo.txt", "a")

# # file.write("\nlemon")
# # # print(file.closed)
# # file.close()

# # with open("demo.txt", "r", encoding="utf-8") as file:
# #    print(file.read())
# #    print(file.closed)
# #    file.read("occu")

# f=open("demo.txt", "w")
# for i in range (6):
#     marks=int(input("marks: "))
#     f.write(str(marks)+"\n")
#     # f.close()



# # a = []

# # for i in a:
# #     a.append(int(i))

# # f.close()

# f.sort(reverse=True)
# total=0
# for i in range (5):
#     total=total+[]
# per=total/500 *100 
# print(total)  
# # a=[]
# # for i in a:
# #     a.append(int(i))
# # f.close()

# # a.sort()




f = open("demo.txt", "w")

for i in range(6):
    marks = int(input("Enter marks: "))
    f.write(str(marks) + "\n")

f.close()

f=open("demo.txt","r")
data=f.read()
print(data)
f.close()



f = open("demo.txt", "r")

a = []

for i in f:
    a.append(int(i))

f.close()


a.sort(reverse=True)

total = 0

for i in range(5):
    total = total + a[i]

per = total / 500 * 100

print("Best of five:", total)
print("Percentage:", per)

f = open("demo.txt", "a")

f.write("Best of five: " + str(total) + "\n")
f.write("Percentage: " + str(per) + "%\n")

f.close()

# file=("demo.txt","a")
# file.write(per)
