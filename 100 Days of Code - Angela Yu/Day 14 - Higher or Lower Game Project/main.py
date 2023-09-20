import os
import secrets
from game_data import DATA
from art import logo, vs


def main():
    def game_over():
        value = get_values("Would you like to play again? ", "restart")
        if value == "y":
            main()
        else:
            exit()

    def get_account(account_list):
        single_account = secrets.choice(account_list)
        account_list.remove(single_account)
        return single_account

    def get_values(prompt, typing):
        while True:
            try:
                match typing:
                    case "restart":
                        value = input(prompt).lower()
                        if value.isalpha() and (value == "y" or value == "n"):
                            return value
                        else:
                            print("Error: Input not valid. Value must be 'y' or 'n'")
                    case "guess":
                        value = input(prompt).upper()
                        if value.isalpha() and (value == "A" or value == "B"):
                            return value
                        else:
                            print("Error: Input not valid. Value must be 'A' or 'B'")
            except ValueError:
                print("Error: value not a proper input. Please try again")

    def create_menu(acc1, acc2, results, get_input):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"{logo}"
              f"Compare: {acc1['name']}, a {acc1['description']} from {acc1['country']}"
              f"{vs}"
              f"Against: {acc2['name']}, a {acc2['description']} from {acc2['country']}\n"
              f"{results}")

        if get_input != "noinput":
            guess = get_values("Who has more followers? ", "guess")
            return guess
        else:
            game_over()

    def check_user(guess, acc1, acc2, tot_points):
        if guess == "A":
            if acc1['follower_count'] > acc2['follower_count']:
                tot_points += 1
                return tot_points, f"Correct, {acc1['name']} has more followers! Points: {tot_points}", "continue"
            else:
                return tot_points, f"Incorrect, {acc2['name']} has more followers! Points: {tot_points}", "end"
        elif guess == "B":
            if acc1['follower_count'] < acc2['follower_count']:
                tot_points += 1
                return tot_points, f"Correct, {acc2['name']} has more followers! Points: {tot_points}", "continue"
            else:
                return tot_points, f"Incorrect, {acc1['name']} has more followers! Points: {tot_points}", "end"

    points, result = 0, ""
    account1 = get_account(DATA)

    while True:
        account2 = get_account(DATA)

        user_guess = create_menu(account1, account2, result, "input")

        points, result, breaker = check_user(user_guess, account1, account2, points)
        if breaker == "end" or len(DATA) == 0:
            create_menu(account1, account2, result, "noinput")
        if account2["follower_count"] > account1["follower_count"]:
            account1 = account2


if __name__ == "__main__":
    main()
