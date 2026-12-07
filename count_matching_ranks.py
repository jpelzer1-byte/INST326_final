def count_matching_ranks(hand, target_rank):
    """Count how many cards in a hand have the target rank.

    Args:
        hand: List of 4 card dicts with 'rank' and 'suit' keys.
        target_rank: Card rank string to count, like 'Jack'.

    Returns:
        How many cards in the hand match target_rank.
    """
    matching_count = 0

    for card in hand:
        if card["rank"] == target_rank:
            matching_count += 1

    return matching_count


if __name__ == "__main__":
    test_hand = [
        {"rank": "Jack", "suit": "Hearts"},
        {"rank": "Jack", "suit": "Spades"},
        {"rank": "Queen", "suit": "Clubs"},
        {"rank": "King", "suit": "Diamonds"},
    ]

    result = count_matching_ranks(test_hand, "Jack")
    print("Testing count_matching_ranks for 'Jack': Expected 2, Got", result)