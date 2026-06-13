from art import Logo
print(Logo)

import random

random_num = random.randint(1, 100)
# print(random_num)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")

difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")

if difficulty == "easy":
    lives=10
else:
    lives=5

game_over = False

while not game_over:

    print(f"You have {lives} attempts remaining to guess the number.")
    guess = int(input("Make a guess: "))

    if guess > random_num:
        print("Too High")
        lives -= 1

    elif guess < random_num:
        print("Too Low")
        lives -= 1

    else:
        print(f"You got it! The answer was {random_num}.")
        game_over = True

    if not game_over:
        if lives == 0:
            print(f"You've run out of guesses. The number was {random_num}.")
            game_over = True
        else:
            print("Guess Again\n")







