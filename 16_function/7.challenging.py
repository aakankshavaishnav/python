# Define analyze_number(number) that returns three values: the absolute value, whether it is even, and the number of digits. Do not use abs(); assume the input is an integer.
def analyze_number(number):
	absolute_value = number if number >= 0 else -number
	is_even = number % 2 == 0
	digit_count = len(str(absolute_value))
	return absolute_value, is_even, digit_count
print(analyze_number(29))

# Define calculate_stats(a, b, c) that returns the smallest, largest, and sum of three numbers.
def calculate_stats(a,b,c):
	smallest = min(a, b, c)
	largest = max(a, b, c)
	total = a + b + c
	return smallest, largest, total

print(calculate_stats(10,46,37))  

# Define make_sentence(subject, verb, object) that returns a sentence. Call it with keyword arguments in a different order.
def make_sentence(subject,verb,object):
	return subject,verb,object
sentence=make_sentence(subject="they",verb="are",object="working")
print(sentence)

# Define apply_discount(price, discount=0) that returns the final price after subtracting the discount percentage. Assume discount is between 0 and 100.
def apply_discount(price, discount=0):
	return price - (price * discount / 100)
print(apply_discount(233))

# Define calculate_pay(hours, rate=200, bonus=0) that returns hours * rate + bonus. Try different combinations of positional and keyword arguments.
def calculate_pay(hour,rate=200,bonus=0):
	return hour*rate+bonus 
print(calculate_pay(23,bonus=34))

# Define compare(a, b) that returns two values: "A is greater", "B is greater", or "Equal" as the first value, and the absolute difference as the second value. Do not use abs().
def compare(a,b):
	if a>=b :
		print("a is greater")
	elif b>=a:
		print("b is greater")
	else :
		print("eqaul") 

print(compare(8,9))\

# Define convert_temperature(value, scale="C"). If scale is "C", convert Celsius to Fahrenheit; if "F", convert Fahrenheit to Celsius. Return the converted value. Assume the scale is valid.
def convert_temperature(value, scale="C"):
	if scale == "C":
		return value * 9 / 5 + 32
	return (value - 32) * 5 / 9

print(convert_temperature(90))

# Define calculate_result(marks, passing_marks=35) that returns "Pass" if marks meet the passing mark and "Fail" otherwise.
def calculate_result(marks,pssing_marks=35):
	if marks>=35:
		print("pass")
		return marks
	else:
		print("fail")
print(calculate_result(56))  

# Define order_summary(item, quantity=1, price=100, delivery_fee=40) that returns the total cost. Use keyword arguments to change only the delivery fee.
def order_summary(item,quantity=2,price=700,delivery=90):
    total_cost= quantity*price*delivery
    return total_cost
print(order_summary("rice",))

