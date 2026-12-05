import random
import hangman_art
import hangman_words

lives = 6
chosen_word = random.choice(hangman_words.word_list)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print(placeholder)

game_over = False
correct_letters = []

while not game_over:
    guess = input("Guess a letter: ").lower()
    display = ""

    if guess in chosen_word:
        print(guess + " is in the word")
    else:
        lives -= 1
        print(f"Wrong guess! You have {lives} lives left.")
        if lives == 0:
            game_over = True
            print("You lose!")
            print(f"The word was: {chosen_word}")

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    
    print(display)

    if "_" not in display:
        game_over = True
        print("You win!")

    print(hangman_art.stages[lives])
