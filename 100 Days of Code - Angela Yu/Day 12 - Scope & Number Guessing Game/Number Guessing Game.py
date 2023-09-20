"""
    @TODO
    CONSOLE PRINTS
        I'm thinking of a number between 1 and 100.
        Choose a difficulty: Type 'easy' or 'hard':

    easy gets 10 attempts
    hard gets 5 attempts

    LOOP
        CONSOLE PRINTS You have x attempts remaining to guess the number.
        IF ATTEMPTS = 0:
            PRINT YOU LOSE
            EXIT
        Make a guess: (User guesses)
        IF GUESS NOT NUMBER:
            CONSOLE PRINTS "Too High." or "Too Low."
        IF GUESS = NUMBER:
            You got it! The answer was x.

"""

import secrets


def main():
    def get_values(prompt, typing):
        while True:
            try:
                match typing:
                    case "difficulty":
                        value = input(prompt).lower()
                        if value.isalpha() and (value == "easy" or value == "hard"):
                            return value
                        else:
                            print("Error: Input not valid. Value must be 'easy' or 'lower'")
                    case "restart":
                        value = input(prompt).lower()
                        if value.isalpha() and (value == "y" or value == "n"):
                            return value
                        else:
                            print("Error: Input not valid. Value must be 'y' or 'n'")
                    case _:
                        value = int(input(prompt))
                        return value
            except ValueError:
                print("Error: value not a proper input. Please try again")

    def restart():
        restart_game = get_values("Would you like to try again? ", "restart")
        if restart_game == 'y':
            main()
        else:
            exit()

    def get_difficulty():
        difficulty = get_values("Choose a difficulty: Type 'easy' or 'hard': ", "difficulty")
        if difficulty == "easy":
            total_attempts = 10
        else:
            total_attempts = 5
        return total_attempts

    def check_guess(number):
        if guess == number:
            print(f"You got it! The answer was {number}")
            restart()
        elif guess > number:
            print("Too High.")
        elif guess < number:
            print("Too Low.")

    print(
        " _   _                 _                  _____                              \n"
        "| \ | |               | |                / ____|                              \n"
        "|  \| |_   _ _ __ ___ | |__   ___ _ __  | |  __ _   _  ___  ___ ___  ___ _ __ \n"
        "| . ` | | | | '_ ` _ \| '_ \ / _ \ '__| | | |_ | | | |/ _ \/ __/ __|/ _ \ '__|\n"
        "| |\  | |_| | | | | | | |_) |  __/ |    | |__| | |_| |  __/\__ \__ \  __/ |   \n"
        "|_| \_|\__,_|_| |_| |_|_.__/ \___|_|     \_____|\__,_|\___||___/___/\___|_|   \n"
        " ______ ______ ______ ______ ______ ______ ______ ______ ______ ______ ______ \n"
        "|______|______|______|______|______|______|______|______|______|______|______|\n"
    )

    number = secrets.randbelow(101)
    print(f"I'm thinking of a number between 1 and 100.")
    attempts = get_difficulty()

    while attempts > 0:
        guess = get_values("Make a guess: ", "number")
        check_guess(number)
        attempts -= 1

        if attempts == 0:
            print(f"You have no more attempts remaining, the number was {number}.")
            restart()
        else:
            print(f"You have {attempts} attempts remaining to guess the number.")


if __name__ == "__main__":
    main()
