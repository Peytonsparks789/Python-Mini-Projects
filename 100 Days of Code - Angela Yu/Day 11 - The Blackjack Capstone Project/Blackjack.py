import os
import secrets


def blackjack():
    def shuffle():
        """
        Takes a dictionary containing all cards in a deck of cards, and shuffles them
        :return: shuffled_deck is returned which contains a list of nested lists that represent each card in a deck of cards
        """
        start_deck, shuffled_deck = {
            "Spades": {"Ace": [1, 11], "Two": 2, "Three": 3, "Four": 4, "Five": 5, "Six": 6, "Seven": 7, "Eight": 8,
                       "Nine": 9, "Ten": 10, "Jack": 10, "Queen": 10, "King": 10},
            "Hearts": {"Ace": [1, 11], "Two": 2, "Three": 3, "Four": 4, "Five": 5, "Six": 6, "Seven": 7, "Eight": 8,
                       "Nine": 9, "Ten": 10, "Jack": 10, "Queen": 10, "King": 10},
            "Diamonds": {"Ace": [1, 11], "Two": 2, "Three": 3, "Four": 4, "Five": 5, "Six": 6, "Seven": 7, "Eight": 8,
                         "Nine": 9, "Ten": 10, "Jack": 10, "Queen": 10, "King": 10},
            "Clubs": {"Ace": [1, 11], "Two": 2, "Three": 3, "Four": 4, "Five": 5, "Six": 6, "Seven": 7, "Eight": 8,
                      "Nine": 9, "Ten": 10, "Jack": 10, "Queen": 10, "King": 10}
        }, []
        while len(start_deck) > 0:
            random_suit = secrets.choice(list(start_deck.keys()))
            random_card = secrets.choice(list(start_deck[random_suit].keys()))

            shuffled_deck.append([random_suit, random_card, start_deck[random_suit][random_card]])

            del start_deck[random_suit][random_card]
            if len(start_deck[random_suit]) == 0:
                del start_deck[random_suit]

        return shuffled_deck

    def remove_card(deck):
        """
        Removes the top card from the deck
        :param deck: List containing deck of cards to be altered
        :return: Deck of cards with top card removed
        """
        deck.remove(deck[0])
        return deck

    def draw(deck, total, hand):
        """
        Draws cards from the deck, puts them in the provided hand, then removes the card from the deck list
        :param deck: List containing deck of cards to be altered
        :param total: Total number of times that a card should be drawn
        :param hand: List containing a players hand that needs to be altered
        :return: Hand with newly drawn cards and deck with same cards removed
        """
        for i in range(0, total, 1):
            hand.append(deck[0])
            remove_card(deck)
        return hand, deck

    def initialize(deck):
        player, dealer = [], []
        deck = shuffle()
        player, deck = draw(deck, 2, player)
        dealer, deck = draw(deck, 2, dealer)
        return player, dealer, deck

    def calculate(hand):
        total, separate_aces = 0, []

        # Calculate total of all values besides aces
        for card in hand:
            # Separate aces to calculate later
            if card[1] == "Ace":
                separate_aces.append(card)
            else:
                total += card[2]

        # Calculate optimal value of aces
        for ace in separate_aces:
            if total + ace[2][1] <= 21:
                total += ace[2][1]
            else:
                total += ace[2][0]

        return total

    def get_values(prompt, typing):
        while True:
            try:
                match typing:
                    case "move":
                        value = input(prompt)
                        if value.isalpha() and (value.lower() == "hit" or value.lower() == "stay"):
                            return value.lower()
                        else:
                            print("Error: Input not valid. Value must be 'Hit' or 'Stay'")
                    case _:
                        value = input(prompt)
                        if value.lower() == "y" or value.lower() == "n":
                            return value
                        else:
                            print("Error: Input not valid. Value must be 'y' or 'n'")
            except ValueError:
                print("Error: value not a proper input. Please try again")

    def dealer_turn(dealer, deck):
        dealer_total = calculate(dealer)
        while dealer_total <= 17:
            dealer, deck = draw(deck, 1, dealer)
            dealer_total = calculate(dealer)
        return dealer, deck

    def render_cards(hand, dealer, end):
        suit_icons = {"Spades": "♠", "Hearts": "♥", "Clubs": "♣", "Diamonds": "♦"}
        rank_abbreviations = {"Jack": " J", "King": " K", "Queen": " Q", "Ace": " A", "Two": " 2", "Three": " 3", "Four": " 4", "Five": " 5", "Six": " 6", "Seven": " 7", "Eight": " 8", "Nine": " 9", "Ten": "10"}

        card_lines = [[] for _ in range(7)]

        for suit, rank, value in hand:
            suit_ico = suit_icons.get(suit, suit)
            value = rank_abbreviations.get(rank, value)

            # Generate lines for the current card
            card_lines[0].append("┌─────────┐")
            card_lines[1].append("│ {}       │".format(suit_ico))
            card_lines[2].append("│         │")
            card_lines[3].append("│   {}    │".format(value))
            card_lines[4].append("│         │")
            card_lines[5].append("│       {} │".format(suit_ico))
            card_lines[6].append("└─────────┘")

        if dealer and len(hand) > 0 and not end:
            print("The Dealer's Hand:")
            for i in range(1, 6):
                card_lines[i][0] = "│         │"
        elif dealer and end:
            print(f"The Dealer's Hand: {calculate(hand)}")
        else:
            print(f"Your Hand: {calculate(hand)}")

            # Print the cards horizontally
        for i in range(7):
            print(" ".join(card_lines[i]))

    def game_over(winner):
        if winner is True:
            print("Game over, you win!")
        elif winner == "tie":
            print("It's a tie!")
        else:
            print("Game over, you lose")

        replay = get_values("Would you like to play again? y/n ", "end")
        if replay == "y":
            clear_screen(False, False)
            blackjack()
        else:
            exit()

    def clear_screen(error, error_msg):
        """
        Clears the calculator and prints error messages if any are provided.
        :param error: Boolean value that if True, prints error_msg to console.
        :param error_msg: The error message provided, that will be printed to console.
        """
        if error:
            print(error_msg)
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')

    logo = """
    .------.            _     _            _    _            _    
    |A_  _ |.          | |   | |          | |  (_)          | |   
    |( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
    | \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
    |  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
    `-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
          |  \/ K|                            _/ |                
          `------'                           |__/           
    """

    deck = shuffle()
    player, dealer, deck = initialize(deck)
    print(logo)
    render_cards(dealer, True, False)
    render_cards(player, False, False)

    while True:
        user_action = get_values("Hit or Stay: ", "move")
        match user_action:
            case "hit":
                player, deck = draw(deck, 1, player)
                clear_screen(False, False)
                print(logo)
                if calculate(player) > 21:
                    render_cards(dealer, True, True)
                    render_cards(player, False, False)
                    game_over(False)
                else:
                    render_cards(dealer, True, False)
                    render_cards(player, False, False)
            case "stay":
                dealer, deck = dealer_turn(dealer, deck)
                clear_screen(False, False)
                print(logo)
                render_cards(dealer, True, True)
                render_cards(player, False, False)
                break
    if calculate(player) < calculate(dealer) <= 21:
        print(calculate(player), calculate(dealer))
        game_over(False)
    elif calculate(player) == calculate(dealer):
        game_over("tie")
    else:
        game_over(True)


if __name__ == "__main__":
    blackjack()
