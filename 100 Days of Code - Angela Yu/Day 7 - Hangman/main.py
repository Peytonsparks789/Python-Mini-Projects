import random
import nltk
import os
import string
from hangman_art import hangman_art, logo


def gui(stage, gui_word, guess_bank):
    # Removes previous art on new guess
    os.system('cls' if os.name == 'nt' else 'clear')

    # Print out the hangman art
    print(logo)
    print(hangman_art[stage])
    print(' '.join(str(x) for x in gui_word))

    # Colors the letters in guess_bank then prints to screen
    if len(guess_bank) != 0:
        guess_bank = [f'\033[92m{letter}\033[0m' if letter in gui_word else f'\033[91m{letter}\033[0m' for letter in guess_bank]
        print(f"Attempted guesses: {', '.join(guess_bank)}")
    print('\n')


def play_again():
    while True:
        user_input = input("Do you want to play again? (y/n): ").lower()
        if user_input == 'y':
            return True
        elif user_input == 'n':
            return False
        else:
            print("\033[91mInvalid input. Please enter 'y' or 'n'.\033[0m")


def generate_word():
    # Get list of words to choose from
    nltk.download('brown')
    from nltk.corpus import brown
    dictionary = [word.lower() for word in brown.words() if
                  len(word) >= 5 and all(c not in string.punctuation for c in word)]

    # Get random word
    word = list(random.choice(dictionary))
    print(len(dictionary))

    # Retrieve blank list same length as word
    blank = []
    for _ in word:
        blank += '_'

    return word, blank


def get_input(guess_bank):
    # Get user input and validate that it is a letter
    while True:
        user_input = input("Enter a letter: ").lower()
        if not user_input.isalpha() or len(user_input) != 1:
            print("\033[91mError, value not acceptable\033[0m")
        # Run this if user already guessed letter assigned to guess
        elif user_input in guess_bank:
            print("\033[91mValue already guessed\033[0m")
        else:
            break

    return user_input


def validate_input(word, guess, gui_word, stage, guess_bank):
    # Increment stage if guess is not in word. Exit if final stage reached
    if guess not in word:
        stage += 1
        if stage == 6:
            gui(stage, gui_word, guess_bank)
            print(f"\033[91mYou lose... the word was '{''.join(word)}'\033[0m")
            if play_again():
                # Clear the screen before starting a new game
                os.system('cls' if os.name == 'nt' else 'clear')
                main()
            else:
                exit()
    else:
        # Append letter to all necessary places in gui_word
        for i in range(len(word)):
            if word[i] == guess:
                gui_word[i] = guess
    return gui_word, stage


def main():
    stage = 0
    guess_bank = []

    # Generate random word
    word, gui_word = generate_word()

    # Retrieve gui in game stage 0
    gui(stage, gui_word, guess_bank)

    # Determine if victory or run regular game loop
    while stage != 6:
        if '_' not in gui_word:
            print("\033[92mYou Win!\033[0m")
            break
        else:
            guess = get_input(guess_bank)
            guess_bank.append(guess)
            gui_word, stage = validate_input(word, guess, gui_word, stage, guess_bank)
            gui(stage, gui_word, guess_bank)
    if play_again():
        # Clear the screen before starting a new game
        os.system('cls' if os.name == 'nt' else 'clear')
        main()
    else:
        exit()


if __name__ == "__main__":
    main()
