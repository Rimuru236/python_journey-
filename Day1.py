# #.......... Printing Messages to the console ..........
# print("Hello World!")
# # The text above tell the computer to print a message to the user which says
# #Hello world. only the text within the "" are printed out
#
# #.......... Concatenation ..........
# print("Hello" + "Angela")
# #It joins both strings together into one. The output will be "HelloAngela"
#
# # to give space between the two names we can do the following
# print("Hello " + "Angela") #A seen a space was added at the end of "Hello"
#
# #OR
# print("Hello " + " " +"Angela") # the " " gives space between both names

#===========================================================
# print(Day 1- String Manipulation")
# print("String Concatenation is done with the "+" sign.")
#  print('e.g print("Hello " + "world")')
# print(("New lines can be created with a backslash and n.")
#This section of code below has an error which needs to be fixed
#The correction can be seen below
#==============================================================
# #Correction of code above
# print("Day 1- String Manipulation")
# print("String Concatenation is done with the '+' sign.")
# print('e.g print("Hello" + "world").')
# print("New lines can be created with a backslash and n.")
# #===============================================================

#........ The Input Function ........
# input("What is your name?")
# print(input("What is your name?"))
# print("Hello " + input("What is your name? "))

#=============================================
#Exercise: Print out the number of characters in a string
# name = input("What is your name? ")
# print(len(name))
#OR
# print(len(input("What is you name? ")))
#OR
# name = input("What is your name?")
# length = len(name)
# print(length)
#=============================================


#1.4
# #.......... Variables ..........
# message = "Hello Python world!"
# print(message)
# #Here we assigned a variable to the text "Hello python world!" called message
# #and when we can want to print the message, all we need to do is to call the
# #variable tha was created and the text "Hello Python world!" will be printed
#
# message = "Hello Python Crash Course World!"
# print(message)
# # as seen above you can change the value of the variable in the program at any
# # time abd python will always keep track of its current value
#
# #Variable names can contain only letters,numbers and underscores but
# # should not start a with number
# #spaces should not be used in variable names
# #do not use python keywords a variable names e.g 'python'
# #variable names should be short but descriptive

# name = input("What is your name?")
# length = len(name)
# print(length)

#========================================================
#Exercise: To switch the values of the variables around
# a = input("a: ")
# b = input("b: ")
#
# c = a
# a = b
#
# print("a = " + a)
# print("b = " + b)

#Correction
# a = input("a: ")
# b = input("b: ")
#
# c = a
# a = b
# b = c
#
#
# print("a = " + a)
# print("b = " + b)

#Task to do
#Create a greeting for this program
#Ask the user for the city that they grew up in
#Ask the user for the name of a pet
#Combine the name of their city and pet to show them their band name
#Make sure the input cursor shows on a new line

# print("Welcome to the Band Name Generator")
# city = input("What's the name of the city you grew up in?\n")
# pet = input("What's your pet's name?\n")
# print("Your band could be ", city + ", " + pet)
#

# Other Tasks
# name = input("Enter your name: ")
# age  = input("Enter your age: ")
# print("Hello " + name + ". You are " + age + " years old.")

# Exercise 1: Greetings Program
#Ask the user for their name and print a greeting
# name = input("Enter your name: ")
# print("Hello " + name + " " + "Welcome to python")

# Exercise 2: Favorite Food
#Ask the user for
#-their name
#-their favorite food

# name = input("Enter your name: ")
# food = input("Enter your food: ")
# print("Hello " + name + " " + "Your favorite food is " + food)

# Exercise 3: Simple Bio
#Ask use for
# Name
# Age
# Country

# name = input("Enter your name: ")
# age = input("Enter your age: ")
# country = input("Enter your country: ")
#
# print("My name is " + name)
# print("I am " + age + " " + "years old")
# print("I live in " + country)

# Exercise 4: Username Generator
#Ask user for
#first name
#favorite number

# name = input("Enter your name: ")
# number = int(input("Enter a number: "))
# print("Your username is: " + name + str(number))

# Exercise 5: Dream Company
#Create a program that ask Users:
# Name
# Dream job
# Dream Company

# name = input("Enter your name: ")
# job = input("Enter your dream job: ")
# company = input("Enter your dream company: ")
# print("Hello " + name + "!")
# print("Your dream is to become a " + job + " " + "and work at " + company)

