"""Hangman is a word-guessing game where players try to reveal a hidden word.

Guess one letter at a time. Correct guesses reveal matching letters; incorrect
guesses use up a life. Reveal the whole word before running out of lives to win.
"""

# import sys
# from pathlib import Path

# # Add the root directory (100-Days-of-Code-Python-Pro) to Python's search path
# sys.path.append(str(Path(__file__).resolve().parent.parent))

import random
from hangman_art import logo, stages
from hangman_words import word_list
from utils.clear_console import clear

print(logo)

chosen_word = random.choice(word_list)
word_length = len(chosen_word)

game_over = False
lives = 6

display = []
for _ in range(word_length):
    display += "_"

print(f"{' '.join(display)}")

while not game_over:
    guess = input("\nGuess a letter: ").lower()
    clear()
    
    if guess in display:
        print(f"You've already guessed {guess}.")

    for position in range(word_length):
        letter = chosen_word[position]
        if letter == guess:
            display[position] = letter
    
    if guess not in chosen_word:
        lives -= 1
        if 3 <= lives <= 5:
            print(f"Eep, you guessed: {guess}, that's not in the word. 😱 You have {lives} chances left before the hangman makes his final judgment.")
        elif 1 <= lives < 3:
            print(f"You guessed: {guess}, that's not in the word. You have {lives} chances left 😢...the hangman is coming!!!")
        elif lives == 0:
            game_over = True
            print(f"OOh nooo. The hangman got youu! The answer was: {chosen_word}.😭😭")
    
    print(f"{' '.join(display)}")

    if "_" not in display:
        game_over = True
        print("WOOOOT! You've escaped the hangman's noose! 🥲 YOU WINNN!!!! 🥳")

    print(stages[lives])
