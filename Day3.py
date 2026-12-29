# #.......... Conditional Statement ..........
# #the IF and ELSE Statements
# #Comparison Operators
# #Operator     Meaning
# #...<         Greater than
# #...>         Less than
# #...>=        Greater than or equal to
# #...<=        Less than or equal to
# #...==        Equal to
# #...!=        Not equal to
print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster!")
else:
    print("Sorry, you cannot ride the rollercoaster!")

# #Exercise
# # #write a program that checks if a number is even or odd
number = int(input("Which number do you want to check "))

#using the modulo concept
if number % 2 == 0:
    print("This is an even number")
else:
    print("This is an odd number")


# #.......... Nested if and elif statements ..........
print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age < 12:
        print("Please pay $5")
    elif age <= 18:
        print("Please pay $7.")
    else:
        print("Please pay $12.")
else:
    print("Sorry, you cannot ride the rollercoaster!")
#
# #Execrise
height = float(input("enter your height in m: "))
weight = float(input("enter your weight in kg: "))

bmi = round(weight / height ** 2)

if bmi < 18.5:
    print(f"Your bmi is {bmi}, you are underweight")
elif bmi > 18.5 and  bmi < 25:
    print("you are normal")
elif bmi > 25 and bmi < 30:
    print("you are overweight")
elif bmi > 30 and bmi < 35:
    print("you are obese")
else:
    print("you are clinically obese")

# #.......... Correction ..........
height = float(input("enter your height in m: "))
weight = float(input("enter your weight in kg: "))

bmi = round(weight / height ** 2)

if bmi < 18.5:
    print(f"Your bmi is {bmi}, you are underweight")
elif bmi >= 18.5 and  bmi < 25:
    print(f"Your bmi is {bmi}, you are normal")
elif bmi >= 25 and bmi < 30:
    print(f"Your bmi is {bmi}, you are overweight")
elif bmi >= 30 and bmi < 35:
    print(f"Your bmi is {bmi},you are obese")
else:
    print(f"Your bmi is {bmi},you are clinically obese")

# #.......... Exercise two ..........
year = int(input("which year do you want to check? "))

if year % 4 ==0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("leap year")
        else:
            print("not leap year")
    else:
        print("leap year")
else:
    print("not leap year")

# #---------- OR ----------
#
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print("Is a leap year")
else :
    print("Is not a leap year")


# #.......... Multiple if statements in Succession ..........
print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age < 12:
        bill = 5
        print("Child tickets are $5")
    elif age <= 18:
        bill = 7
        print("Youth tickets are $7.")
    else:
        bill = 12
        print("Adult tickets are  $12.")

    wants_photo = input("Do you want a photo taken? Y or N. ")
    if wants_photo == "Y" or "y":
        #Add $3 to their bill
        bill +=3

    print(f"Your final bill is  ${bill}")

else:
    print("Sorry, you cannot ride the rollercoaster!")

# #Exercise
# #.......... Pizza Order Exercise ..........
# # print("Welcome to the Python Pizza Deliveries!")
# # size = input("What size pizza do you want? S, M, or L: ")
# # add_pepperoni = input("Do you wish to add pepperoni? Y or N: ")
# # extra_cheese = input("Do you wish to extra cheese? Y or N: ")
# #
if size == "S" or "s":
    small = 15
    if add_pepperoni == "Y" or "y":
        small += 2
    if extra_cheese == "Y" or "y":
        small += 3
        print(f"Your final bill is ${small}")
elif size == "M" or "m":
    medium = 20
    if add_pepperoni == "Y" or "y":
        medium += 2
    if extra_cheese == "Y" or "y":
        medium += 3
        print(f"Your final bill is ${medium}")
elif size == "L" or "l":
    large = 25
    if add_pepperoni == "Y" or "y":
        large += 2
    if extra_cheese == "Y" or "y":
        large += 3
        print(f"Your final bill is ${large}")
else:
    print("Sorry, I did not understand your size.")



# #.......... Correction ..........
# # print("Welcome to the Python Pizza Deliveries!")
# # size = input("What size pizza do you want? S, M, or L: ")
# # add_pepperoni = input("Do you wish to add pepperoni? Y or N: ")
# # extra_cheese = input("Do you wish to extra cheese? Y or N: ")
# #
bill = 0
if size.lower() == "s":
    bill +=15
elif size.lower() == "m":
    bill +=20
elif size.lower() == "l":
    bill +=25

if add_pepperoni.lower() == "y":
    if size.lower() == "s":
        bill +=2
    else:
        bill +=3

if extra_cheese.lower() == "y":
    bill +=1

print(f"Your final bill is: ${bill}")
#
# #.......... Logical Operators ..........
# #AND
# #OR
# #NOT
#
print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age < 12:
        bill = 5
        print("Child tickets are $5")
    elif age <= 18:
        bill = 7
        print("Youth tickets are $7.")
    elif age >=45 and age <= 55:
        print("Everything is going to be ok. Have a free ride on us!")
    else:
        bill = 12
        print("Adult tickets are  $12.")

    wants_photo = input("Do you want a photo taken? Y or N. ")
    if wants_photo.lower() == "y":
        #Add $3 to their bill
        bill +=3

    print(f"Your final bill is  ${bill}")

else:
    print("Sorry, you cannot ride the rollercoaster!")

#
# #.......... Exercise ..........
# #.......... Love Calculator ..........
print("Welcome to the Love Calculator")
name1 = input("What is your name? \n")
name2 = input("What is their name? \n")

combined_string = name1 +  name2
lower_case_string = combined_string.lower()

t = lower_case_string.count('t')
r = lower_case_string.count('r')
u = lower_case_string.count('u')
e = lower_case_string.count('e')

true = t + r + u + e

l = lower_case_string.count('l')
o = lower_case_string.count('o')
v = lower_case_string.count('v')
e = lower_case_string.count('e')

love = l + o + v + e

love_score = int(str(true) + str(love))

if (love_score < 10) or (love_score > 90):
    print(f"Your love score is {love_score}, you go together like coke and mentos.")
elif (love_score >= 40) and (love_score <= 50):
    print(f"Your love score is {love_score}, you are alright together.")
else:
    print(f"Your love score is {love_score}")


# #---------- Code Review Exercise -----------
# #---------- Treasure Island ----------
#
# print("Welcome to Treasure Island")
# print("Your mission is to find the treasure.")
# choice= input(print("You're at a cross road. Where do you want to go? Type 'left' or 'right'.\n"))
# other = str
# colour = str
# if choice == 'left':
#     print("Welcome to a lake. There is an Island in the middle of the lake. Type 'wait' to wait for a boat. Type 'swim to swim across'")
#     if other == 'wait':
#         print("You arrived at the Island unharmed. There is a house with 3 doors. One red, one yellow and one blue. which colour do you choose?")
#         if colour == 'red':
#             print("You won, you found the treasure")
#         elif colour == 'yellow':
#             print("You exited the Island")
#         else:
#             print("You entered a room of beast. Game Over")
#     else:
#         print("You swam and drowned in the lake")
# else:
#     print("Game Over")
#
# Correction1
# ---------- Treasure Island ----------
print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************
''')

print("Welcome to Treasure Island!")
print("Your mission is to find the treasure.")

choice = input("You're at a crossroad. Where do you want to go? Type 'left' or 'right'.\n").lower()

if choice == "left":
 print("You arrive at a lake. There is an island in the middle of the lake.")
 other = input("Type 'wait' to wait for a boat or 'swim' to swim across.\n").lower()
 if other == "wait":
     print("You arrive at a lake. There is no island.")
     print("There is a house with 3 doors: one red, one yellow, and one blue.")
     colour = input("What colour do you choose?\n").lower()

     if colour == "red":
         print("You won, You found the treasure")
     elif colour == "yellow":
         print("You exited the island")
     elif colour == "blue":
         print("You entered a room full of beast. Game Over!")
     else:
         print("Invalid Choice. Game Over!")
 else:
     print("You swam across and drowned in the lake. Game Over!")
else:
     print("Game Over!")


