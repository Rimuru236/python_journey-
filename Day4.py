#========== Randomisation and Python Lists ==========
#---------- Random Module ----------
#from sympy.polys.subresultants_qq_zz import row2poly

#A module is a section or part of a code responsible for different
#set of functionality

import random
random_integer = random.randint(1, 100)
print(random_integer)
#
#0.000000 - 0.99999999....
random_float = random.random() #always generates a number between 0 and 1 but what
# # of a situation where you want you generate a random floating point number between 0 and 5
print(random_float)
#
# #Solution
random_float = random.random() * 5
print(random_float)
#
# #As seen from the solution above, we multiply the random float point number by 5
# # thus increasing the range, same can be said for the others.
#
love_score = random.randint(1, 100)
print(f"Your love score is {love_score}")


#Excerise
#Vertiual coin toss program, such that when you run the code it gives you tails or head based on the random
# number generated
#
import random
random_side = random.randint(0, 1)
if random_side == 1:
    print("Heads")
else:
    print("Tails")




#----------- Lists ----------
#A list is a data structure. In python lists always start with "[", and ends with "]"
#and in-between, items are Separated by a ","

states_of_america = ["Delaware", "Pennsylvania",
                     "New Jersey", "Georgia"]
print(states_of_america[2])
# #Postive index
# # This indexes start from the first of the item of the list e.g 0, "Delaware" as seen above.
# # They always start from "0"
#
# #Negative index
# # This indexes start from the end of the list "Georgia".
# # They always start with a "-1"
#
# # Now if you want to change an item within the list for example the spelling of "Delaware"
# # to "Delware" what we do is
states_of_america[0] = "Delware"
print(states_of_america[0]) #or
print(states_of_america)
# #The output will show that the spelling has benn changed
#
# #And if you wanted to add a new item to the list we do the following
states_of_america.append("Rhode Island")
print(states_of_america)
#Now what happens here is the new state "Rhode Island" has been added
# to the  end of the list. Now what of a situation where we have to add more
# than item at the end of the lists, we use the "extend" function as seen below

#states_of_america.extend(["Akere","Emile","Nji"])




#---------- Coding Exercise ----------
import random
names_string = input("Give me everybody's names, separated by a comma. ")
names = names_string.split(",")
num_items = len(names)

random_choice = random.randint(0, num_items - 1)
person_who_will_pay=names[random_choice]
print(person_who_will_pay + " is going to buy the meal today!")

# #----- OR -----
import random
names_string = input("Give me everybody's names, separated by a comma. ")
person_who_will_pay = random.choice(names_string.split(","))
print(person_who_will_pay + " is going to buy the meal today")



#---------- Nesting Lists Inside other Lists ----------
states_of_america = [ "Delaware", "Pennsylvania", "New Jersey", "Georgia", "Connecticut",
                     "Massachusetts", "Maryland", "South Carolina", "New Hampshire",
                     "Virginia", "New York", "North Carolina", "Rhode Island",
                     "Vermont", "Kentucky", "Tennessee", "Ohio", "Louisiana", "Indiana",
                     "Mississippi", "Illinois", "Alabama", "Maine", "Missouri", "Arkansas",
                     "Michigan", "Florida", "Texas", "Iowa", "Wisconsin", "California", "Minnesota",
                      "Oregon", "Kansas", "West Virginia", "Nevada", "Nebraska", "Colorado",
                      "North Dakota", "South Dakota", "Montana", "Washington",  "Idaho",
                     "Wyoming", "Utah", "Oklahoma", "New Mexico", "Arizona", "Alaska", "Hawaii"]

number_of_states = len(states_of_america)
print(states_of_america[number_of_states])

fruits = ["Strawberries", "Nectarines", "Apples", "Grapes", "Peaches",
               "Cherries", "Pears"]
vegetables = ["Spinach", "Kale", "Tomatoes", "Celery", "Potatoes"]

dirty_dozen = [fruits, vegetables]
print(dirty_dozen)

#---------- Coding Exercise  ----------
row1 = ["","",""]
row2 = ["","",""]
row3 = ["","",""]
map = [row1,row2,row3]
print(f"{row1}\n{row2}\n{row3}")
position = input("Where do you want to put the treasure")

horizontal = int(position[0])
vertical = int(position[1])

selected_row = map[vertical - 1]
selected_row[horizontal - 1] = "X"

#OR map[vertical - 1][horizontal - 1] = "X"

print(f"{row1}\n{row2}\n{row3}")



#---------- Coding Project: Rock, Paper, Scissors Game ----------
# import random
#
rock = 0
paper = 1
scissors = 2

print("What do you choose?")
choice = int(input("Type 0 for Rock, 1 for Paper, 2 for Scissors "))
print(f"You chose {choice}")

computer = random.randint(0,2)
print(f"Computer chose {computer}")

if choice == 0 and computer == 0:
    print("Its a Draw")
elif choice == 0 and  computer == 1:
        print("You lose ")
elif choice == 0 and computer == 2:
        print("you win")
elif choice == 1 and computer == 1:
        print("Its a Draw")
elif choice == 1 and computer == 0:
        print("You win ")
elif choice == 1 and computer == 2:
        print("You lose ")
elif choice == 2 and computer == 2:
        print("Its a Draw")
elif choice == 2 and computer == 1:
        print("You win ")
elif choice == 2 and computer == 0:
        print("You lose ")
else:
    print("Invalid Choice")

#The code above this my way of doing.
# now for other ways of doing it will be seen below

#Second way of doing it:
# ---------- Coding Project: Rock, Paper, Scissors Game ----------

import random

print("What do you choose?")

choice = int(input("Type 0 for Rock, 1 for Paper, 2 for Scissors: "))

rock = 0
paper = 1
scissors = 2

computer = random.randint(0, 2)

print(f"You chose: {choice}")
print(f"Computer chose: {computer}")

if choice < 0 or choice > 2:
    print("Invalid choice! Please enter 0, 1, or 2.")

elif choice == computer:
    print("It's a draw!")

elif choice == 0 and computer == 2:
    print("You win!")

elif choice == 1 and computer == 0:
    print("You win!")

elif choice == 2 and computer == 1:
    print("You win!")

else:
    print("You lose!")

