# Guess the number

import random
import logo_art
EASY_LEVEL_ATTEMPTS = 10
HARD_LEVEL_ATTEMPST = 5
def set_difficulty(level_chosen):
    if level_chosen == 'easy':
        return EASY_LEVEL_ATTEMPTS
    else:
        return HARD_LEVEL_ATTEMPST
def check_answer(guessedNumber,answer,attempts):
    if guessedNumber < answer: 
        print("your guess is too Low")
        return attempts-1
    elif guessedNumber > answer:
        print("your guess is to high")
        return attempts-1
    else:
        print(f"your guess is right... The answer was {answer}")
def game():
    print(logo_art.logo)
    print("Let me think of a number between 1 to 50")
    answer = random.randint(1,50)
    level = input("Choose the level of difficulty ..Type'easy' or 'hard':")
    attempts = set_difficulty(level)
    guessedNumber = 0
    while guessedNumber != answer:
        print(f"You have {attempts} remaining to guess the number:")
        guessedNumber = int(input("Guess a number:"))
        attempts = check_answer(guessedNumber,answer,attempts)
        if attempts == 0:
            print("you are out of guesses ..You lose!")
            return # TO exit form while loop
        elif guessedNumber != answer:
            print("Guess again")    
game()            