s = "a3b2c1"
result = ""

for i in range(0, len(s), -1):
    letter = s[i]
    count = int(s[i + 1])
    result += letter * count


# Q=3. Check whether both halves are palindromes
# str = "abacbc"
# n=int(input("Enter a number: "))
# N = len(str)

# first_half = str[:N // 2]
# second_half = str[N // 2:]

# if first_half==first_half[::-1] and second_half==second_half[::-1]:
#         print("yes")
# else:
#     print("no")

def is_palindrome(s):
        return s == s[::-1] 
is_palindrome("tururr")



#Q=4 . Count a character in a string
# sts=input("enter your str: ")
# count=0
# if len(sts)>0:
#     for ch in sts.lower():
#         if ch =="a":
#             count+=1
#     print(count)


# Q=5    Q5. Reverse a string using a loop
sts=input("enter your str: ")
rev=""

