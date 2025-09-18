# 1. Name:
#      Ian Holm
# 2. Assignment Name:
#      Lab 01: Guessing Game
# 3. Assignment Description:
#      This program is a number guessing game. The user picks a positive number, and the program randomly selects a number between 1 and that number. The  user then tries to guess the number, receiving feedback on whether their guess is too high or too low, until they guess correctly. The program keeps track of the number of guesses and the unique numbers guessed.
# 4. What was the hardest part? Be as specific as possible.
#      This project was pretty easy since it was just a review of python basics. The hardest part was remembering the specific syntax for things in python, like converting inputs to integers and things like that. The hardest part of the program was probably inputing the guesses to the list if they were unique guesses.
# 5. How long did it take for you to complete the assignment?
#      30 minutes

import random

print("This is a number guessing game.")
print("Try to guess the number in the smallest number of guesses.")

num = int(input("Pick a positive number."))
random_number = random.randint(1, num)
guesses = 0
guessed_nums = []

while True:
    guess = int(input("Now guess a number between 1 and " + str(num) + ": "))
    if guess < 1 or guess > num:
        print("Your guess is out of range. Please try again.")
        continue
    guesses += 1
    if guess not in guessed_nums:   
        guessed_nums.append(guess)
    if guess < random_number:
        print(" Too low!")
    elif guess > random_number:
        print(" Too high!")
    else:
        print(" You got it!")
        print(" It took you " + str(guesses) + " guesses.")
        print(" You guessed these numbers: " + str(guessed_nums))
        break