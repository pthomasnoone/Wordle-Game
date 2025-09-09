from words import word_list
from art import logo
import random

yellow_icon = "🟨"
green_icon = "🟩"
gray_icon = "⬛"

letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
 'U', 'V', 'W', 'X', 'Y', 'Z']

# Lets the player make a guess
def player_guess():
    while True:
        guess = input(f"\n\nWhat is your guess?: ").upper()
        # Checks if guess uses only letters and the guess has 5 characters
        if all(char in letters for char in guess) and len(guess) == 5:
            return check_guess(guess, secret_word)
        else:
            print("Invalid Guess")

# Converts the guess into colored symbols
def check_guess(guess, answer):
    updated_icons = ""
    for num in range(5):
        if list(guess)[num] in list(answer):
            if list(guess)[num] == list(answer)[num]:
                updated_icons += green_icon
            else:
                updated_icons += yellow_icon
        else:
            updated_icons += gray_icon
    return updated_icons

continue_playing = True

while continue_playing:
    print(logo)
    secret_word = random.choice(word_list)
    guesses = 6
    while guesses > 0:
        print(f"\n\n You have {guesses} guesses")
        guesses -= 1
        word_icons = player_guess()
        print(f"\n\n{word_icons}")
        if word_icons == "🟩🟩🟩🟩🟩":
            print(f"\n\nYou got it in {6 - guesses} guesses!")
            continue_playing = False
            break
    if continue_playing:
        print("\n\nYou ran out of guesses!")
    continue_playing = False





