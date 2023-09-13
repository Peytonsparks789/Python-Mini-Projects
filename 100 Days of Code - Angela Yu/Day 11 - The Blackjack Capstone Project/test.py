def render_cards(hand, dealer):
    suit_icons = {"Spades": "♠", "Hearts": "♥", "Clubs": "♣", "Diamonds": "♦"}
    rank_abbreviations = {"Jack": "J", "King": "K", "Queen": "Q", "Ace": "A"}

    card_lines = [[] for _ in range(7)]  # Initialize a list for each line of a card

    for suit, rank, value in hand:
        suit_ico = suit_icons.get(suit, suit)  # Use the dictionary to get the icon or keep the suit name
        value = rank_abbreviations.get(rank, value)

        # Generate lines for the current card
        card_lines[0].append("┌─────────┐")
        card_lines[1].append("│ {}       │".format(suit_ico))
        card_lines[2].append("│         │")
        card_lines[3].append("│    {}    │".format(value))
        card_lines[4].append("│         │")
        card_lines[5].append("│       {} │".format(suit_ico))
        card_lines[6].append("└─────────┘")

    if dealer and len(hand) > 0:
        print("The Dealer's Hand:")
        for i in range(1, 6):  # Lines 1 to 5 for the first card
            card_lines[i][0] = "│         │"
    else:
        print("Your Hand:")

            # Print the cards horizontally
    for i in range(7):
        print(" ".join(card_lines[i]))

deck = [['Clubs', 'Nine', 9], ['Hearts', 'Seven', 7], ['Hearts', 'Queen', 10], ['Clubs', 'Nine', 9]]
render_cards(deck, True)

