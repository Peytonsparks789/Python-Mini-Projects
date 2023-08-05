import random
from values import rock, paper, scissors


# Return dictionary of values from values.py
def get_values():
    values = {"rock": rock, "paper": paper, "scissors": scissors}
    return values


# Have computer generate random value
def get_computer(values):
    computer = random.choice(list(values.keys()))
    return computer


# Get user input and validate that it is acceptable
def get_user(values):
    while True:
        # Have user choose value
        user = input("Rock, Paper, Scissors? ").lower()
        match user:
            # Value is in defined dictionary values
            case value if value in list(values.keys()):
                break
            # Value not in defined dictionary values
            case _:
                print("Error, output not Rock, Paper, or Scissors...")
    return user


# Check both user and pc input and determine outcome
def generate_outcome(user, computer):
    # Outcome for a tie
    if user == computer:
        outcome = "Draw"
    # Outcome for user victory
    elif (user == "rock" and computer == "scissors") or \
            (user == "paper" and computer == "rock") or \
            (user == "scissors" and computer == "paper"):
        outcome = "You Win!"
    # Outcome for computer victory
    else:
        outcome = "You Lose"
    print(f"You chose:\n{eval(user)}\nComputer Chose:\n{eval(computer)}\n{outcome}")


def main():
    values = get_values()
    user = get_user(values)
    computer = get_computer(values)
    generate_outcome(user, computer)


if __name__ == "__main__":
    main()
