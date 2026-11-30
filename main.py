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
    final_icons = ""
    answer_letter_list = list(answer)

    for num in range(5):
        if list(guess)[num] in answer_letter_list:
            if list(guess)[num] == answer_letter_list[num]:
                updated_icons += green_icon
                # Replaces the green letter from the list that contains the letters in the answer with a green icon
                answer_letter_list[num] = green_icon
            # Possible yellow or gray, adds the letter to the icon string
            else:
                updated_icons += list(guess)[num]
        else:
            updated_icons += gray_icon
    for char in updated_icons:
        # Finds the characters in the icon string that are either yellow or gray
        if char in letters:
            # If the guessed letter is still in the answer list of letters, adds yellow icon, removes from list
            if char in answer_letter_list:
                answer_letter_list.remove(char)
                final_icons += yellow_icon
            # If the guessed letter is not in the answer list of letters, adds a gray icon
            else:
                final_icons += gray_icon
        else:
            final_icons += char
    return final_icons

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





