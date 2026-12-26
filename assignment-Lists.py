#LISTS
fruits = ["banana", "orange", "grapes", "peach", "kiwi"]
fruits = fruits + ["mango"]
fruits = fruits[:1] + ["apple"] + fruits[1:]
print("Final List:", fruits)
print("Total Fruits:", len(fruits))

# 2 SUM AND AVERAGE
marks = [85, 90, 78, 92, 88]
total_marks = sum(marks)
average_marks = total_marks / len(marks)
decimal_average = round(average_marks, 2)
highest_mark = max(marks)
print("Total Marks:", total_marks)  
print("Average Marks:", decimal_average)
print("Highest Mark:", highest_mark)        

#3 EVEN AND ODD COUNTER

numbers = [12, 7, 33, 40, 18, 5, 21]
even_numbers = []
odd_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers = even_numbers + [num]
    else:
        odd_numbers = odd_numbers + [num]
        
print("Even Numbers:", even_numbers)
print("Odd Numbers:", odd_numbers)

#4  manual reverse 
numbers = [1, 2, 3, 4, 5]
reversed_list = []

for num in numbers:
    reversed_list = [num] + reversed_list

print(reversed_list)

#5 REMOVE DUPLICATES
numbers = [3, 5, 3, 8, 9, 1, 8]
new_list = []

for num in numbers:
    if num not in new_list:
        new_list.append(num)

print(new_list)

#6 second largest number

numbers = [45, 12, 89, 67, 89, 23]
largest = numbers[0]
second_largest = None
for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num

    elif num < largest:
        if second_largest == None or num > second_largest:
            second_largest = num

print("Largest:", largest)
print("Second Largest:", second_largest)

# 7 SHOPPING LIST 
items = []

while True:
    name = input("Enter item name (or done to stop): ")

    if name.lower() == "done":
        break

    items.append(name)

print("\nYour Shopping List:")

for i in range(len(items)):
    print(i + 1, ".", items[i])
    
#8 common elements
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]
common = []
for num in a:
    if num in b:
        common.append(num)

print("Common Elements:", common)

#9 LIST COMPREHENSION
squares = [num ** 2 for num in range(1, 11)]
print(squares)

#B
divisible = [num for num in range(1, 51) if num % 7 == 0]
print(divisible)

#10 nested lists
students = [
    ["ali", 85],
    ["sara", 92],
    ["usman", 78],
    ["Ayesha", 95]
]
names = []
marks = []

for student in students:
    names.append(student[0])
    marks.append(student[1])

print("Names and Marks:")

for i in range(len(names)):
    print(names[i], marks[i])
highest = marks[0]
topper = names[0]
for i in range(len(marks)):
    if marks[i] > highest:
        highest = marks[i]
        topper = names[i]

# Calculate average
total = 0

for mark in marks:
    total = total + mark

average = total / len(marks)
print("Topper:", topper)
print("Class Average:", average)