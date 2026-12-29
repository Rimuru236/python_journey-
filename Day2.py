#Starting Day Two
#What I will be learning
#-Data Types
#-Numbers
#-Operations
#-Type Conversion
#-f-Strings
#=================================================================
#Primitive Data Types
#String: A string or group of characters e.g "Hello"
#note: programmers always start counting from 0 when it comes to strings
#example:
print("Hello"[4]) #The output is "o"

#Integer: A number without any decimal place
#example
print(123 + 456)

#Float: A number with a decimal place
print(3.45 + 4.45)

#Boolean: Only has two values which are True or False
#===================================================================
#You can only concatenate a string and not integer

num_char = len(input("What is your name?\n"))

print(type(num_char))

#..... type conversion, changing one data type to another .....
num_char = len(input("What's your name? "))
new_num_char = str(num_char)
print("Your name has " + new_num_char + " characters.")

#other
a = float(123)
print(type(a))
#
print(70 + float("100.5")) # if you notice here "100.5" on a norm is string so it should look like 70 + "100.5"
# #which will normally give you an error but because it was  changed  using float i.e float("100.5") the string was
# #changed into a float, now allowing it possible to add 70 to it to give you 170.5 as the output
#
# #Same is true in reverse as seen below
print(str(70) + str(100))
# #as you can see above 70 and 100 are integers but where changes to strings using str, which give an output of 70100
# #instead of 170, because they were changed to strings

#========================================================================
#.....Exercise.
#Write a program that adds the digit in a 2-digit number. e.g. if the input was 35, then the output should be 3 + 5 = 8
two_digit_number = input("Type a two digit number: ")
new_number = int(two_digit_number)
print(two_digit_number[0]+[1])

#.....Correction
two_digit_number = input("Type a two digit number: ")
print(type(two_digit_number))

first_digit = two_digit_number[0]
second_digit = two_digit_number[1]
#
result = int(first_digit) + int(second_digit)
print(result)
#As seen from above, what was done was, the first and second digits were gotten
# using subscripting then were later changed or converted from string to int

#Practice
three_digit_number = input("Type a three digit number: ")
first_digit = three_digit_number[0]
second_digit = three_digit_number[1]
third_digit = three_digit_number[2]
result = int(first_digit) + int(second_digit) + int(third_digit)
print(result)

#.......... Mathematical Operations ..........
# we have
# "+" : addition.
# # example 2 + 3
print(2+3)
# # "-" : subtraction
# #example 7-4
print(7 - 4)
# # "*" : multiplication
# # example 3 * 3
print( 3 * 3)
# # "/" : division
# # example 6/2
print(6/2)
# # "**" : exponent
# #example 2 ** 3 i.e 2*2*2, 2 ** 5 i.e 2 * 2 * 2 * 2 * 2
print( 2 ** 3)

#When you have more than one mathematical operation on the same line of code,
# there is priority order that is followed e.g. like "*" and "/" are considered first class,
# meaning they are executed first. It follows the rule or order
# PEMDAS which stands for
# Parentheses ()
# Exponents **
# Multiplication *
# Division /
# Addition +
# Subtraction -

# print(3 * 3 + 3 / 3 - 3) #Note the calculation goes from left to right
# First we did 3 * 3 which gives 9 so it
# becomes 9 + 3/3 - 3
# Second we did 3/3 which gives 1 so it
# becomes 9 + 1 - 3
# Third we do the 9 + 1 which gives 10 so it
# becomes 10 - 3 / 3-3 which gives the output 7

# changing the line of code to give 3 as output instead of 7
#print(3 * 3  / 3 - 0)
#for the output to be 3, there are two ways to go about it
#either 10-7 = 3 or 9/3 = 3
#...... Correction
# print(3 * (3+3) / 3-3)
# First we do the parentheses which is (3 + 3)
# which gives 6 so we have (3 * (6) / 3-3)
# Second we do 3 * (6)
# which is 18 so we have 18 / 3 - 3
# Third we do 18/3
# which gives 6 so we have 6 - 3
# Which gives the output of 3

#Exercise BodyWeight calculator
height = input("Enter Height in m: ")
weight = input("Enter Weight in kg: ")

new_weight = int(weight)
new_height = float(height)
bmi = new_weight /new_height **2
print(int(bmi))

#Correction
height = input("Enter Height in m: ")
weight = input("Enter Weight in kg: ")

bmi = int(weight) / float(height) **2
bmi_as_int = int(bmi)
print(bmi_as_int)

#Other Mathematical Operations
print(round(8/3)) # This  round up a number e.g 2.66666 is rounded up to 3
print(round(8/3,2)) # This rounds up to two decimal places  e.g 2.66666 is rounded up to 2.67
#
print(8 // 3) # another way of presenting your answer as a whole number


answer  = 4/2
answer /= 2
print(answer)

score = 0
score += 2
print(score)
# This is handy when you have to manipulate a value based on its previous value

#.......... f-Strings ..........
#Makes it easy to mix strings and different datatypes
#
Score = 0
height = 1.8
isWinning = True
#
# #f-String
print(f"your score is: {Score}, your height is {height}, your winning is {isWinning}")
# all the different datatypes listed above got converted into a string and the "{}" where used to call the variables
# directly into the string to make conversion easy

#Exercise
# Create a program using maths and f-strings that tells us how many days, weeks, months
# we have left if we live until 90 years old

#Note: we have 365 days, 52 weeks, and 12 months

age = input("What is your current age? ")
days = 365
weeks = 52
months = 12
limit =  days + weeks + months
print(limit)

new_days = age * days
new_weeks = age * weeks
new_months = age * months
print(f"You have {new_days}, {new_weeks} weeks, and {new_months} months left.")
print(new_days, new_weeks, new_months)

# #.......... Correction
age_as_int = int(age)
years_remaining = 90 - age_as_int
days_remaining = years_remaining * 365
weeks_remaining = years_remaining * 52
months_remaining = years_remaining * 12

message = f"You have {days_remaining}, {weeks_remaining} weeks, {months_remaining} months left."
print(message)

#.......... Exercise: Building  a tip calculator
print("Welcome to the tip calculator")
bill = float(input("What was the total bill? "))
tip = (int(input("What percentage tip would you like to give? 10, 12, or 15? ")))
people = int(input("How many people to split the bill? "))

final_bill = bill * tip/100
final_bill += bill/people
print(f"Each person should pay: {final_bill}")

# .......... Correction ..........
print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $ "))
tip = int(input("How much tip would you like to give? 10, 12, or 15 "))
people = int(input("How many people to split the bill? "))

bill_with_tip = tip/100 * bill + bill
bill_with_tip /= people
print(f"Each person should pay : ${bill_with_tip:.2f}")


