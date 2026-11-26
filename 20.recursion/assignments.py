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
def answer(n):
    if n == 0:
        return 0

    return n + answer(n - 1)

print(answer(3))

# Section B — Basic Recursive Problems
# QUESTION 4
def countdown(n):
    if n==0:
        print("done")
        return
    print(n)
    countdown(n-1)
countdown(3)
# ===================
# QUESTION 5
def countup(n):
    if n==0:
        return 
    countup(n-1)
    print(n)

countup(4)    
    
# =================
# QUESTION 7

def total(n):
    if n == 0:
        return 0

    return n + total(n - 1)

print(total(5)) 

# =================
# QUESTION 8
def factorial(num):
    if num ==1:
        return 1
    return num*factorial(num-1)
print(factorial(4))
# print(factorial(0))


# ===============
# QUESTION 9
def digit_sum(n):
    if n==0:
        return 0
    return n%10 + digit_sum(n//10)

print(digit_sum(583))


# =================
# QUESTION 10
def power(a,n):
    if n==0:
        return 1
    return a*power(a,n-1)

print(power(2,5))

# ===============
# QUESTION 11
def count_digit(n):
    if n<10:
        return 1 
    return 1+ count_digit(n//10) 

print(count_digit(4545))


# ======================
# SECTION D
# This function gives the wrong result for factorial(0). Fix the base case.
# QUESTON 16
def factorial(n):
    if n == 1:
        return 1

    return n * factorial(n - 1)

print(factorial(4))
#===========
# QUESTION 17
def stop_at_zero(n):
    if n == 0:
        return

    stop_at_zero(n)

 #fibonacci numbers
#  QUESTION 13
def fibonacci(n):
    if n==0:
        return 0
    if n==1:
        return 1
    return fibonacci (n-1)+ fibonacci(n-2)
print(fibonacci(6))


# QUESTION 14
def reverse(text):
    if len(text)<=1:
        return text
    return reverse(text[1:])+text[0]
print(reverse("cat"))


count =0
def count():
    if   