# # import csv
# import csv

# # with open('students.csv', 'r', encoding='utf-8', newline='') as file:
# #     reader = csv.reader(file)
# #     for row in reader:
# #         print(row)


# # writer 
# with open('students.csv', 'w', encoding='utf-8', newline='') as file:
#     writer = csv.writer(file)
#     # writer.writerow(['name', 'marks'])
#     writer.writerows([['name','marks'],['Ravi', 80], ['Neha', 90],['coco',84]])


# ===============================
with open('demo.txt', 'r', encoding='utf-8') as file:
    words = file.read().lower().split()
# print(words)
frequency = {}
for word in words:
    word = word.strip('.,!?;:')
    if word != '':
        frequency[word] = frequency.get(word, 0) + 1

print(frequency)



words = ["apple", "mango", "apple"]
frequency = {}
for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
print(frequency)
