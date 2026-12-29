# #---------- Functions ---------
#A function is a re-suable block of code that does a specific
# task. you define it once, then call it whenever you need it

#Some examples can be seen below

# #Example1:
def my_function():
    print("Hello World")
    print("Hello Again")
my_function()

# #Example2:
def my_function():
    age = str(input("What is your age? "))
    print(f'{age}')
my_function()
#
#Example3:
def add(a, b):
    return  a + b
result = add(1, 2)
print(result)
#
# #Example4:
def add():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    return a + b

result = add()
print(result)

#Example5:
def describe_pet(animal_type, pet_name):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")
describe_pet('hamster', 'harry')


#---------- While Loops ----------
#the while loop runs as long as, or while, a certain condition is true

#Example:
current_number = 1
while current_number <= 10:
    print(current_number)
    current_number += 1

#Example1:
prompt = input("Tell me something, and I will repeat it back to you:")
prompt += "\nEnter 'quit' to end the program. "

message = ""
while message != 'quit':
    message = input(prompt)
    print(message)

# #Example2:
active = True
while active:
    message = input(prompt)

    if message == 'quit':
        active = False
    else:
        print(message)

#Example3:
#Using Breaks in Loops
prompt = input("\nPlease enter the name of the city you have visited: ")
prompt += "\n(Enter 'quit' when you are finished.)"

while True:
    city = input(prompt)
    if city == "quit":
        break
    else:
        print(f"I'd love to go to {city.title()}!")

#Example4:
#Using continue in a loop
#Rather than breaking out of a loop entirely without
# executing the rest of its code, you can use the continue
# statement to return to the beginning of the loop, based on
# the result of a conditional test. For example, consider a loop
# that counts from 1 to 10 but prints only the odd numbers in
# that range:

current_number = 0
while current_number < 10:
    current_number += 1
    if current_number % 2 == 0:
        continue
    print(current_number)