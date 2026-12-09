# Blackjack is a card game in which players compete against the computer (dealer).
# The goal is to make a hand whose value is as close to 21 as possible without going over.
# Number cards count as their face value, face cards count as 10, and aces count as 11
# unless that would make the hand exceed 21, in which case the ace counts as 1.
# Players can draw additional cards to improve their hand, but bust by exceeding 21.
# The dealer (computer) must necessarily draw another card if its total is below 17.
# A two-card 21 (an ace and a 10-value card) is a blackjack and generally beats a regular 21.
# The computer plays its hand according to the set dealer rules, and the closer valid hand to 21 wins.

import random
from art import logo
from utils.clear_console import clear

def blackjack():
    print(logo)
    print("Welcome to Blackjack!")
  
    player_cards = []
    computer_cards = []
    cards =  [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

    def ace_check(cards):
        if sum(cards) > 21 and 11 in cards:
            cards.remove(11)
            cards.append(1)

    for _ in range(2):
        player_cards.append(random.choice(cards))
        computer_cards.append(random.choice(cards))
        player_score = sum(player_cards)
        computer_score = sum(computer_cards)
        ace_check(player_cards)
        ace_check(computer_cards)

    print(f"Your cards: {player_cards}, current score: {player_score}")
    print(f"Computer's first card: {computer_cards[0]}")

    play_game = True

    while play_game:
        if player_score == 21:
            print("Blackjack! You win!")
            play_game = False
            break
        elif player_score > 21:
            print("You went over. You lose.")
            play_game = False
            break

        draw_card = input("Type 'y' to get another card, type 'n' to pass: ")
        if draw_card == "y":
            player_cards.append(random.choice(cards))
            player_score = sum(player_cards)
            ace_check(player_cards)
            print(f"Your cards: {player_cards}, current score: {player_score}")
        else:
            # The dealer (computer) must necessarily draw another card if its total is below 17.
            while computer_score < 17:
                computer_cards.append(random.choice(cards))
                computer_score = sum(computer_cards)
                ace_check(computer_cards)

            print(f"Your final hand: {player_cards}, final score: {player_score}")
            print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")

            if computer_score > 21 or player_score > computer_score:
                print("You win!")
            elif player_score < computer_score:
                print("You lose.")
            else:
                print("It's a draw.")

            play_game = False

while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == "y":
    clear()
    blackjack()
