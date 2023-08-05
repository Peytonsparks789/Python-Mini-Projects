# [Interactive Coding Exercise] Heads or Tails
# You are going to write a virtual coin toss program. It will randomly tell the user "Heads" or "Tails".

import random


def check_match(value, guess):
    if value == guess:
        print(f"Correct! Coin landed on {value}")
        return True
    else:
        print(f"Incorrect. Coin landed on {value}. Try again!")
        return False


def get_value():
    value = random.randint(0, 1)
    match value:
        case 0:
            value = "Heads"
        case 1:
            value = "Tails"
    return value


def get_input(value):
    while True:
        guess = input("Heads or Tails? ").title()
        match guess:
            case "Heads":
                finish = check_match(value, guess)
                return finish
            case "Tails":
                finish = check_match(value, guess)
                return finish
            case _:
                print(f"Error, value {value} is not an acceptable input")


def main():
    while True:
        value = get_value()
        finish = get_input(value)

        if finish:
            break


if __name__ == "__main__":
    main()
