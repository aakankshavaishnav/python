# def show(n):
#     if n == 0:
#         print("Stop")
#         return

#     print(n)
#     show(n - 1)
#     print(n)

# show(2)


# =============
# def count(n):
#     if n == 0:
#         return
    

#     count(n -1)
# print(count(3))

# # # =======
# def answer(n):
#     if n == 0:
#         return 0

#     return n + answer(n - 1)

# print(answer(3))

# # Section B — Basic Recursive Problems
# # QUESTION 4
# def countdown(n):
#     if n==0:
#         print("done")
#         return
#     print(n)
#     countdown(n-1)
# countdown(3)
# # ===================
# # QUESTION 5
# def countup(n):
#     if n==0:
#         return 
#     countup(n-1)
#     print(n)

# countup(4)    
    
# # =================
# # QUESTION 7

# def total(n):
#     if n == 0:
#         return 0

#     return n + total(n - 1)

# print(total(5)) 

# # =================
# # QUESTION 8
# def factorial(num):
#     if num ==1:
#         return 1
#     return num*factorial(num-1)
# print(factorial(4))
# # print(factorial(0))


# # ===============
# # QUESTION 9
# def digit_sum(n):
#     if n==0:
#         return 0
#     return n%10 + digit_sum(n//10)

# print(digit_sum(583))


# # =================
# # QUESTION 10
# def power(a,n):
#     if n==0:
#         return 1
#     return a*power(a,n-1)

# print(power(2,5))

# # ===============
# # QUESTION 11
# def count_digit(n):
#     if n<10:
#         return 1 
#     return 1+ count_digit(n//10) 

# print(count_digit(4545))


# # ======================
# # SECTION D
# # This function gives the wrong result for factorial(0). Fix the base case.
# # QUESTON 16
# def factorial(n):
#     if n == 1:
#         return 1

#     return n * factorial(n - 1)

# print(factorial(4))
# #===========
# # QUESTION 17
# def stop_at_zero(n):
#     if n == 0:
#         return

#     stop_at_zero(n)

#  #fibonacci numbers
# #  QUESTION 13
# def fibonacci(n):
#     if n==0:
#         return 0
#     if n==1:
#         return 1
#     return fibonacci (n-1)+ fibonacci(n-2)
# print(fibonacci(6))


# # QUESTION 14
# def reverse(text):
#     if len(text)<=1:
#         return text
#     return reverse(text[1:])+text[0]
# print(reverse("cat"))

# # ASSIGNMENTS 2
# # 1. Sum of Digits at Even Positions
# def even(n):
#     if n==0:
#         return 0
#     digit=n%10
#     n=n//10
#     if n==0:
#         return 0
#     return n%10+even(n//10)

# print(even(36554))


# # 2. Reverse a Number Without Converting It to a String
# def reverse(n):
#     if n==0:
#         return 0


# # Q3. Check palindrome using recursion

# def palindrome(s, start, end):
#     if start >= end:
#         return True

#     if s[start] != s[end]:
#         return False

#     return palindrome(s, start + 1, end - 1)

# word = "level"

# print(palindrome(word, 0, len(word) - 1))

# # Q4. Count a character

# def count_char(s, ch):
#     if s == "":
#         return 0

#     if s[0] == ch:
#         return 1 + count_char(s[1:], ch)

#     return count_char(s[1:], ch)

# print(count_char("programming", "m"))


# ==============
# 3. Check Whether a String Is a Palindrome
# Write a recursive function that accepts a string and returns whether it reads the same forward and backward. The function must compare characters recursively without using loops or slicing.

# Example:
# Input: level
# Output: True
# def count (s,ch):
#     if s=="" :
#         return 0 
#     if s[0]==ch:
#         return 1+ count(s[1:],ch)
#     return count(s[1:],ch)
# print(count("programming","r"))
# \

# 5. Find the Greatest Common Divisor
# Write a recursive function that accepts two positive integers and returns their greatest common divisor (GCD). Do not use built-in GCD functions.

# Example:
# Input: 48, 18
# Output: 6

a=int(input("enter n: "))
b=int(input("enter n: "))
while b !=0:
    a,b=b,a%b

print(a)    

def goc(n,b):
    if n==0:
        return 0
    return 


