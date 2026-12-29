#========== For Loops, Range and Code Blocks ==========
#---------- LOOPS ----------

#----- For Loops -----
#for loops: Use it when you want to iterate
# over a sequence or repeat something for a known number of items.
fruits = ["apple", "peach", "pear"]
for fruit in fruits:
    print(fruit)
    print(fruit + "pie")


#---------- Exercise ----------
#---------- Average Height Exercise ----------
# Program to calculate the average student height from a list of height
student_heights = input("Input a list of student heights: ").split()
for n in range(0, len(student_heights)):
    student_heights[n] = int(student_heights[n])
    print(student_heights[n])

total = sum(student_heights)
print("The total heights is" , total)

long = len(student_heights)
print("The long number is" , long)

average = total / long
print("The average heights is" , average)

#---------- Correction ----------
student_heights = input("Input a list of student heights: ").split()
for n in range(0, len(student_heights)):
    student_heights[n] = int(student_heights[n])
    print(student_heights[n])
print(student_heights)

total_height = 0
for height in student_heights:
    total_height += height
print(total_height)

number_of_students = 0
for student in student_heights:
    number_of_students += 1
print(number_of_students)

average_height = round(total_height / number_of_students)
print(average_height)

#---------- For Loops and range() Function

total = 0
for number in range(1, 101):
    total += number
print(total)


#---------- Exercise: add all even number within the range of 1-100 ----------

total = 0
for number in range (1, 101):
    if number % 2 == 0:
        total += number
print(total)

#--------- Correction ----------

total = 0
for number in range (2, 101, 2):
    total += number
print(total)


#---------- Coding Exercise ----------
#---------- The FizzBuzz Game ----------
#When a number is full divisible by 3, say "Fizz",
# and when divisible by 5 say "buzz" and if the number is divisible by both
# 3 and 5 say "FizzBuzz"
#Let in include within the range of 1-100 and including 100

# ---------- Solution ----------
total = 0
for number in range (1, 102):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 5 == 0:
        print("Buzz")
    elif number % 3 == 0:
        print("Fizz")
    else:
        print(number)



#---------- Coding Exercises ----------
#---------- Py Password generator ----------

import random

letter = ['a','b','c','d','e','f','g','h','i','j','k'
          'l','m','n','o','p','q','r','s','t','v','w','x','y','z'
          'A','B','C','D','E','F','G','H','I','J','K','L','M',
          'N','O','P','Q','R','S','T','V','W','X','Y','Z']
numbers = ['0','1','2','3','4','5','6','7','8','9',]
symbols = ['!','#','$','%','&','(',')','*','+']
print("Welcome to The PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))

password_list = []

for char in range(1, nr_letters + 1):
    password_list.append(random.choice(letter))

for char in range(1, nr_symbols + 1):
    password_list += random.choice(symbols)

for char in range(1, nr_numbers + 1):
    password_list += random.choice(numbers)

print(password_list)
random.shuffle(password_list)
print(password_list)

password = ""
for char in password_list:
    password += char

print(f"Your password is: {password}")
