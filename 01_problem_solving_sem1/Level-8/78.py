# Q78. Largest Positive and Smallest Negative
arr = [1, 2, -3, -4, 5]

largest_positive = max(number for number in arr if number > 0)
smallest_negative = min(number for number in arr if number < 0)

print("Largest positive:", largest_positive)
print("Smallest negative:", smallest_negative)
    