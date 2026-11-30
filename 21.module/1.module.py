# # math module
from math import sqrt, factorial, pi

print(sqrt(64))
print(factorial(5))
print(pi)


# 4.2 Random Module
import random
print(random.randint(1,10))

# #4.3 Statistics Module
import statistics
marks =[76,70,54,33,34]
print(statistics.mean(marks))

# #datetime module
import datetime

today = datetime.date.today()

print(today)

# for year
import datetime

today = datetime.datetime.now().day
# today=today()

print(today)


# 4.5 Calendar Module
import calendar

print(calendar.month(2027, 7))

# 