from art import logo
from utils.clear_console import clear
import random

print(logo)

while True:
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    choice = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()

    if choice == "easy":
        attempts = 10
    elif choice == "hard":
        attempts = 5
    else:
        print("Invalid difficulty. Please choose 'easy' or 'hard'.")
        continue

    chosen_number = random.randint(1, 100)
    print(f"You have {attempts} attempts remaining to guess the number.")

    while attempts > 0:
        guess = int(input("Make a guess: "))

        if guess == chosen_number:
            print(f"You got it! The answer was {chosen_number}.")
            break
        elif guess > chosen_number:
            print("Too high.")
        else:
            print("Too low.")

        attempts -= 1
        if attempts > 0:
            print(f"You have {attempts} attempts remaining to guess the number.")
        else:
            print(f"Sorry, you've run out of attempts. The number was {chosen_number}.")

    play_again = input("Would you like to play again? Type 'yes' or 'no': ").lower()
    clear()
    if play_again != "yes":
        break