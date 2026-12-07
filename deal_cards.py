import random

def deal_cards(deck, num_of_players):
    """Deal exactly four cards to each player from a shuffled deck.

    Primary Author: Kayla Zheng
    Techniques claimed: None

    Args:
        deck (list of dict): A list of card dictionaries, each with a 'rank' and
            'suit'. 
        num_of_players (int): The total number of players at the table.

    Raises:
        ValueError: If there are not enough cards in the deck to deal to all
            players.

    Returns:
        list of lists: A list where each inner list represents a player's hand.
        
    Side effects:
        Shuffles the deck and removes cards from it.
    """
    random.shuffle(deck)
    
    cards_needed = num_of_players * 4
    if len(deck)< cards_needed:
        raise ValueError("Not enough cards in the deck")
    
    hands = [] # starts each player with an empty hand
    for i in range(num_of_players):
        hands.append([])
        
    for round in range(4):
        for player in range(num_of_players):
            card = deck.pop(0)
            hands[player].append(card)
            
    return hands

if __name__ == "__main__":
    fake_deck = [{"rank": str(i), "suit": "Spades"} for i in range(52)]
    hands = deal_cards(fake_deck, 4)
    print("Player 1 hand:", hands[0])
    print("Cards left:", len(fake_deck))