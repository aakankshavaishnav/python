# def divide(c,/,*args,d=9,**kwargs):
#     print(type(kwargs))
#     print(type(args))
#     return args,kwargs,c+d
# print(divide(14,15,2,6,p=23))


def add (a,b,c):
    print(a+b+c)
    return a+b+c
# number={"a":10,"b":20,"c":30}
number=10,20,30
print(number)
(add(*number))
    