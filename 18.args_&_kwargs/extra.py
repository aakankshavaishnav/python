# text = "call of duty"
# word = "duty"

# # position = text.find(word)

# if position != -1:
#     print(f'"{word}" found at index {position}')
# else:
#     print(f'"{word}" not found')

# ===================================
# str=input("enter a string: ")
# x=0
# for ch in str:
#     count=0
#     y=0
#     for j in str:
#         if(ch==j):
#             if (y<x):
#                 break
#             else:
#                 count+=1
#         y+=1
#     x+=1
#     if count>0:
#         print(ch,count)

#         #call of duty
# text="call of duty"         
# for ch in text:
#     if ch =="duty":
#         print("found")
#         break
# s"
# text = "97420"

# if "420" in text:
#     print("Caught")
# else:
#     print("Escaped")


# texts = "97420"
# target = "420"
# found = False

# for i in range(len(texts) - len(target) + 1):
#     if texts[i:i + len(target)] == target:
#         found = True
#         break

# if found:
#     print("Caught")
# else:
#     print("Escaped")  

s = "a3b2"
result = ""

i = 0
while i < len(s):
    letter = s[i]
    i += 1

    number = ""
    while i < len(s) and s[i].isdigit():
        number += s[i]
        i += 1

    result += letter * int(number)

print(result)



