import json


def resolve_pig_round(hands, human_name, log_path="round_outcomes.json"):
    """Check if any player has four of a kind and finish the round.

    Looks through each player's 4 cards to see if all four ranks match. If
    someone gets four of a kind, it prints a message, picks who lost the round, 
    saves the round result as JSON, and returns the loser's name. 
    Returns None if nobody has four of a kind yet.

    Args:
        hands: Dict mapping each player name to a list of 4 card dicts.
        human_name: Name of the human player.
        log_path: File path for saving JSON lines of round results.

    Returns:
        Name of the round loser, or None if the round is still going.

    Raises:
        ValueError: If any player does not have 4 cards.
    """
    for player_name, hand in hands.items():
        if len(hand) != 4:
            raise ValueError("Each player must have 4 cards.")

        rank0 = hand[0]["rank"]
        if (
            hand[1]["rank"] == rank0
            and hand[2]["rank"] == rank0
            and hand[3]["rank"] == rank0
        ):
            print("\n" + player_name + " got four " + rank0 + "s!")
            names = list(hands.keys())

            if human_name in names:
                input("Press Enter to react: ")
                if player_name == human_name:
                    if names[-1] != human_name:
                        loser = names[-1]
                    else:
                        loser = names[0]
                else:
                    loser = human_name
            else:
                if player_name != names[-1]:
                    loser = names[-1]
                else:
                    loser = names[0]

            print(loser + " lost the round!")

            round_data = {
                "four_of_a_kind_player": player_name,
                "rank": rank0,
                "loser": loser,
            }
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(round_data) + "\n")

            return loser

    return None


if __name__ == "__main__":
    hands = {
        "Player": [
            {"rank": "7", "suit": "Hearts"},
            {"rank": "4", "suit": "Spades"},
            {"rank": "K", "suit": "Clubs"},
            {"rank": "2", "suit": "Diamonds"},
        ],
        "Bot 1": [
            {"rank": "9", "suit": "Hearts"},
            {"rank": "9", "suit": "Spades"},
            {"rank": "9", "suit": "Clubs"},
            {"rank": "9", "suit": "Diamonds"},
        ],
        "Bot 2": [
            {"rank": "5", "suit": "Hearts"},
            {"rank": "8", "suit": "Spades"},
            {"rank": "J", "suit": "Clubs"},
            {"rank": "Q", "suit": "Diamonds"},
        ],
    }
    print("Round loser:", resolve_pig_round(hands, "Player"))