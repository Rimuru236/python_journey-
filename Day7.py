# #------------ HangMan Project ------------

# #--------------------------------
# #----------Step 1----------------
# #--------------------------------

# import random
#
# word_list = ["ardvark", "baboon", "camel"]
#
# #TODO-1 - Randomly choose a word from the word_list
# # and assign it to a variable called chosen_word
#
# chosen_word = random.choice(word_list)
#
# #TODO-2 - Ask the user to guess a letter and
# # assign their answer to a variable called guess.
# # Make guess lowercase
#
# guess = input("Guess a letter: ").lower()
#
# #TODO-3 - Check if the letter the user guessed (guess)
# # is one of the letters in the chosen_word
# for letter in chosen_word:
#     if letter == guess:
#         print("Correct")
#     else:
#         print("Wrong")
# # while chosen_word != guess:
# #     guess = input("Guess a letter: ").lower()
# #     for letter in chosen_word:
# #         if letter == guess:
# #             print("Correct")
# #         else:
# #             print("Wrong")
#


#-----------------------------------
#---------- Step 2 -----------------
#-----------------------------------


# import random
# word_list = ["aardvark","baboon","camel"]
# chosen_word = random.choice(word_list)
#
# print(f'Psst, the solution is {chosen_word}')
#
# #TODO-1 - Create an empty List called display.
# # for each letter in the chosen_word, add a "_" to
# # 'display'
# # So if the chosen_word is "apple", display should be ["_","_","_","_","_"]
# # with 5 "_" representing each letter to guess
# display = []
# word_length = len(chosen_word)
# for _ in range(word_length):
#     display += "_"
# print(display)
#
# guess = input("Guess the word: ").lower()
#
# #TODO-2 - Loop through each position in the chosen_word;
# # If the letter at that position  matches 'guess' then reveal that letter in
# # the display at the position.
# # e.g. if the user guessed "p" and chosen word was "apple", then display should
# # be ["_","p","p","_","_"].
#
# for position in range(word_length):
#     letter = chosen_word[position]
#     if letter == guess:
#         display[position] = letter
#
# #TODO-3 - Print "display' and you should see the guessed letter in the correct
# # position and every other letter replace with "_"
# print(display)


#-----------------------------------
#---------- Step 3 -----------------
#-----------------------------------

import random

word_list = ["aardvark", "baboon", "camel"]
chosen_word = random.choice(word_list)
word_length = len(chosen_word)

print(f'Psst, the solution is {chosen_word}')

display = []
for _ in range(word_length):
    display += "_"

end_of_game = False

while not end_of_game:
    guess = input("Guess the letter: ").lower()

    for position in range(word_length):
        letter = chosen_word[position]
        print(f"Current position: {position}\n "
              f"Current letter: {letter}\n "
              f" letter: {guess}")
        if letter == guess:
            display[position] = letter


    if "_" not in display:
        end_of_game = True
        print("You win!")


