import os


logo = '''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                       .-------------.
                      /_______________\\
'''


# Retrieve and validate user input
def get_user_input(prompt, typing):
    while True:
        try:
            match typing:
                case "string":
                    value = input(prompt)
                    if value.isalpha():
                        return value
                    else:
                        print("Error: Input not valid. Value should not contain numbers or special characters")
                case _:
                    value = int(input(prompt))
                    return value
        except ValueError:
            print("Error: value not a proper input. Please try again")


# Add new bidder to dict bidders
def new_bidder(bidders, name, bid):
    bidders[name] = bid
    return bidders


# Calculate which bidder in bidders placed the highest bid
def check_winner(bid_records):
    highest_bid = max(bid_records, key=bid_records.get)
    print(f"The winner is {highest_bid} with a bid of {bid_records[highest_bid]}")


def main():
    bidders = {}

    # Run until no more people to bid
    while True:
        print(logo)

        user = get_user_input("What is your name?: ", "string")
        bid = get_user_input("What is your bid?: ", "int")

        bidders = new_bidder(bidders, user, bid)

        others = get_user_input("Are there any other bidders? Y/N ", "string").lower()
        os.system('cls')

        if others == "n":
            check_winner(bidders)
            break


if __name__ == "__main__":
    main()
