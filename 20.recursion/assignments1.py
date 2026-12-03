# 1. Print a Message N Times
# def add (message,n):
#     if n==0:
#         return 1
#     return n*message
# print(add("hello",3))

# 2. Print Even Numbers from 2 to N


# def print_even_numbers(n):
#     if n < 2:
#         return

#     print_even_numbers(n - 2)
#     print(n, end=" ")


# print_even_numbers(10)
# print()


# 3. Find the Sum of Odd Numbers from 1 to N


# def sums(n):
#     if n<1:
#         return 0
#     if n%2==0:
#         return(n-1)
#     return n+sum(n-2)

# print(sums(4))

# # 4. Count How Many Times a Digit Appears

# def digit_appear(n):
#     if n==0:
#         return 0
#     return 


    
# n = int(input("Enter your n: "))
# total = 1

# while n > 0:
#     total = total * (n % 10)
#     n = n // 10

# print(total)


# # 5. Find the Product of Digits

def product (n):
    if n==0:
        return 1
    return ((n%10) *product( n//10))
print(product(234))

# 6. Find the First Digit of a Number
def first_number(n):
    if n<10:
        return n
    return first_number(n//10)
print(first_number(5837))


# 7. Check Whether a Number Contains a Digit

# Q=7 Remove All Occurrences of a Character

def remove_char(s, ch):
    if s == "":
        return ""

    if s[0] == ch:
        return remove_char(s[1:], ch)
    else:
        return s[0] + remove_char(s[1:], ch)


print(remove_char("mississippi", "s"))


# Q=8 Convert Decimal Number to Binary

def binary(n):
    if n == 0:
        return ""

    return binary(n // 2) + str(n % 2)


n = 13

if n == 0:
    print("0")
else:
    print(binary(n))


# Q=9 Check Whether a String Contains Only Digits

def check_digits(x):
    if x == "":
        return True

    if x[0] < "0" or x[0] > "9":
        return False

    return check_digits(x[1:])


print(check_digits("50291"))


# Q=10 Find the Digital Root

def sum_digits(n):
    if n == 0:
        return 0

    return n % 10 + sum_digits(n // 10)


# def digital_root(n):
#     if n < 10:
#         return n

#     return digital_root(sum_digits(n))


print(sum_digits(9875))
