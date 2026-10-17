# Define calculate(a, b) that returns the sum, difference, product, and quotient. Assume b is not zero.
def calculate(a,b):
    sum=a+b
    difference=a-b
    product=a*b
    quotient =a/b
    return sum,product,difference,quotient
result=calculate(10,4)
print(result)

# Define count_digits(number) that returns the number of digits in a non-negative integer. For this exercise, treat 0 as having one digit.
def count_digit(num):
    if num>0:
        print("non zero")
    else:
        print("zero")

count_digit(10)        

# Define classify_number(number) that returns "Positive", "Negative", or "Zero".
def classify_number(num):
    if num>0:
        print("positive")
    elif num<0:
        print("nagative")
    else:
        print("zero")

classify_number(10)       

# Define calculate_total(price, quantity=1) that returns the total price.
def calculate_total(price,quantity):

    total=(price*quantity)
    print(total)

calculate_total(20,8)

# Define create_email(username, domain="example.com") that returns an email address.
def create_email(username, domain="example.com"):
    return f"{username}@{domain}"

print(create_email("coco,", "coclive"))

# Define format_name(first, last, uppercase=False). If uppercase is True, return the full name in uppercase.
def format_name(first, last, uppercase=False):
    full_name = f"{first} {last}"
    if uppercase:
        return full_name.upper()
    return full_name
format_name("rashi","coco",)

# Define percentage(marks, total=100) that returns the percentage. Assume total is not zero.
def percentage(marks, total=100):
    return (marks / total) * 100

print(percentage(80))
print(percentage(45, 50))

#Define convert_minutes(minutes, seconds_per_minute=60) that returns the total seconds.
def convert_minute(minute,second_per_minute=60):
    return(minute*second_per_minute)
print(convert_minute(30))

# Define student_details(name, age, city) and call it using keyword arguments in a different order.
def student_details(name,age,city):
    print(name,age, city)
student_details(name="coco",age=18,city="mars")

# Define bill(item, quantity=1, price=100) that returns the bill amount. Test positional and keyword calls.
def bill (item,quantity=1,price=100):
    return quantity*price
print(bill("rice", 2, 50))
print(bill("bread", quantity=3, price=25))

