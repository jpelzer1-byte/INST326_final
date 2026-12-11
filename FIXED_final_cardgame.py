import json
import random
import time
from pathlib import Path


class Pig:
    """Manage the cards and scores for a three-round Pig match."""

    def __init__(self, player, num_of_players=1):
        """Set up one human player and the requested number of bots."""
        self.player = player

        self.players = [player]
        for bot_number in range(1, num_of_players + 1):
            bot_name = f"Bot{bot_number}"
            if bot_name == player:
                bot_name += " (computer)"
            self.players.append(bot_name)

        self.deck = [{'suit': suit, 'rank': rank}
                     for suit in ('Spades', 'Clubs', 'Hearts', 'Diamonds')
                     for rank in ('Ace', '2', '3', '4', '5', '6',
                                  '7', '8', '9', '10', 'Jack', 'King',
                                  'Queen')
                    ]

        self.hands = {}
        self.scores = {name: 0 for name in self.players}

        self.round_num = 1
        self.total_rounds = 3



    def deal_cards(self, deck, num_of_players):
        """Deal exactly four cards to each player from a shuffled deck.

        Primary Author: Kayla Zheng
        Techniques claimed: None

        Args:
            deck (list of dict): A list of card dictionaries, each
            with a 'rank' and
            'suit'.
            num_of_players (int): The total number of players at the table.

        Raises:
            ValueError: If there are not enough cards in the deck to deal to all
                players.

        Returns:
            list of lists: A list where each inner
            list represents a player's hand.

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

    def assign_hands(self):
        """Deal a fresh hand to each player using complete sets of ranks."""
        ranks = list(dict.fromkeys(card["rank"] for card in self.deck))
        round_ranks = random.sample(ranks, len(self.players))
        round_deck = [card for card in self.deck if card["rank"] in round_ranks]
        dealt_hands = self.deal_cards(round_deck, len(self.players))
        self.hands = {
            name: dealt_hands[index]
            for index, name in enumerate(self.players)
        }
        return self.hands

    # Card selection and passing - Kieran
    def player_choose_card(self, hand):
        """Displays the player's hand and ask which card they want to pass.

        Primary Author: Kieran Yalla
        Techniques Claimed: Sequence unpacking

        Args:
            hand (list of dict): The four cards in the player's hand. 
            Each card contains a rank and suit.

        Returns:
            int: The index of the card the player chooses to pass (0-3).

        Side effects:
            Prints the player's hand and asks for user input.
            Repeats the prompt if the player enters an invalid response.
        """
        print(f"\n{self.player}'s hand:")
        print("----------------------------")

        for index in range(len(hand)):
            card = hand[index]
            print(f"{index + 1}. {card['rank']} of {card['suit']}")

        while True:
            choice = input("\nPick a card to pass (1-4): ").strip()

            if choice in ("1", "2", "3", "4"):
                return int(choice) - 1

            print("Please enter a number from 1 to 4.")

    def pass_cards(self, selected_cards):
        """Pass each player's selected card to the player on their left.

        Primary Author: Kieran Yalla
        Techniques Claimed: Set operations (set difference)

        Args:
            selected_cards (list of int): The index of the card each
            player has chosen to pass.

        Returns:
            list of lists: The updated hands of all players after
            the cards have been passed.

        Raises:
            ValueError: If not everyone has selected a card, a player
            doesnt have four cards, or if a card index is outside
            the range of 0-3.

        Side effects:
            Modifies each player's hand by removing their selected
            card and adding the card received from another player.
        """
        # Josh P. edit
        player_hands = [self.hands[name] for name in self.players]

        if len(selected_cards) != len(player_hands):
            raise ValueError("Not everyone selected a card.")

        for hand in player_hands:
            if len(hand) != 4:
                raise ValueError("Each player needs 4 cards.")

        for card_number in selected_cards:
            if card_number < 0 or card_number > 3:
                raise ValueError("Invalid card number.")

        cards_to_pass = []

        for player in range(len(player_hands)):
            card = player_hands[player].pop(selected_cards[player])
            cards_to_pass.append(card)

        for player in range(len(player_hands)):
            if player == 0:
                player_hands[-1].append(cards_to_pass[player])
            else:
                player_hands[player - 1].append(cards_to_pass[player])

        return player_hands


# What the bot card to choose card - Jian
    def computer_chooosecard(self, hand):
        """Choose which card the computer should pass."""

        if len(hand) != 4:
            raise ValueError("The hand must have 4 cards.")

        counts = {}

        for card in hand:
            rank = card["rank"]

            if rank in counts:
                counts[rank] += 1
            else:
                counts[rank] = 1

        best_rank = None
        most_cards = 0

        for rank in counts:
            if counts[rank] > most_cards:
                most_cards = counts[rank]
                best_rank = rank

        if most_cards == 4:
            return None

        for i in range(len(hand)):
            if hand[i]["rank"] != best_rank:
                return i

    def select_cards(self):
        """Collect player and bot choices in seating order."""
        choices = [self.player_choose_card(self.hands[self.player])]
        for name in self.players[1:]:
            choices.append(self.computer_chooosecard(self.hands[name]))
        return choices

    def start_round(self):
        """Play until someone loses or the deal reaches its pass limit."""
        self.assign_hands()
        print(f"\n--- Round {self.round_num} ---")

        pass_count = 0

        while True:
            loser = self.resolve_pig_round(self.hands, self.player)

            if loser is not None:
                return loser

            if pass_count >= 100:
                print('Draw! Now redealing cards.')
                return None

            selected_cards = self.select_cards()

            self.pass_cards(selected_cards)

            pass_count += 1

    # Round resolution - Josh H.

    def resolve_pig_round(self, hands, human_name, log_path=None):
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
                print("\n=============================")
                print("       Four of a kind!")
                print("       " + player_name + " got four " + rank0 + "s!")
                print("=============================")

                names = list(hands.keys())

             
                reaction_times = {}

                for name in names:
                    if name == player_name:
                        reaction_times[name] = 0
                    elif name == human_name:
                        start = time.monotonic()
                        input("Press Enter to react: ")
                        reaction_times[name] = time.monotonic() - start
                    else:
                        reaction_times[name] = random.uniform(2.0, 4.0)

                loser = max(reaction_times, key=reaction_times.get)

                print(loser + " lost the round!")

                round_data = {
                    "four_of_a_kind_player": player_name,
                    "rank": rank0,
                    "loser": loser
                }

                if log_path is None:
                    log_path = Path(__file__).with_name("round_outcomes.json")

                with open(log_path, "a", encoding="utf-8") as f:
                    f.write(json.dumps(round_data) + "\n")

                return loser

        return None



    def play(self):
        """Play three scored rounds and display the final standings."""
        while not self.round_num > self.total_rounds:
            loser = self.start_round()
            if loser is None:
                continue

            self.update_scores(self.scores, loser, self.round_num)
            self.round_num += 1

        rankings = self.show_leaderboard(self.scores)
        best_score = self.scores[rankings[0]]
        winners = [name for name in rankings if self.scores[name] == best_score]
        if len(winners) == 1:
            print(f"\n{winners[0]} wins!")
        else:
            print(f"\nTied for first: {', '.join(winners)}")

    #updates scoreboard - kayla z.

    def update_scores(self, scores, pig_name, round_num=1):
        """Update the scores after a round and determine if the game is over.

        Primary Author: Kayla Zheng
        Techniques claimed: Optional parameters and/or keyword arguments;
                f-strings containing expressions.

        Args:
            scores (dict): A dictionary where keys are player names (str) and
                values are their current scores (int).
            pig_name (str): The name of the player who was the pig.
            round_num (int, optional): The current round number. Defaults to 1.

        Returns:
            dict: The updated scores dictionary.

        Side effects:
            Modifies the scores dictionary by adding a point to the Pig.
            Prints the round results and updated scores to the console.
            """
        scores[pig_name] += 1
        print("\n=============================")
        print(f"       Round {round_num} Over!")
        print(f"{pig_name} was the last to react and is the pig!")
        print("=============================")

        print("\nCurrent Strikes: ")
        print("----------------------------")
        
        for name in scores:
            strikes = f"{scores[name]} strike" if scores[name] == 1 else f"{scores[name]} strikes"
            print(f" {name}: {strikes}")
        return scores



    #shows leaderboard -jian

    def show_leaderboard(self, scores):
        """Show players from lowest Pig score to highest."""

        if not scores:
            print("No scores yet.")
            return []

        ranked_players = sorted(scores, key=lambda name: scores[name])

        print("\nLeaderboard:")
        print("----------------------------")

        place = 1

        for name in ranked_players:
            points = scores[name]
            strikes = f"{points} strike" if points == 1 else f"{points} strikes"
            print(place, "-", name, "-", strikes)
            place += 1 

        return ranked_players


def main():
    """Run the terminal menu."""
    print("====== Welcome to Pig! ======")
    while True:
        choice = input("\n1. Start\n2. Instructions\n3. Exit\n\nEnter: ").strip()
        if choice == "3":
            return
        if choice == "2":
            print("\n========== INSTRUCTIONS ==========\n")
            print("Choose one card to pass each turn. \nCollect four of a kind.")
            print("When someone matches, the round loser gets one Pig point.")
            print("After three scored rounds, the lowest score wins.")
            print("\n==================================")
            continue
        if choice != "1":
            print("Please choose 1, 2, or 3.")
            continue

        name = input("Enter your name: ").strip()
        if not name:
            print("Please enter a name.")
            continue
        bots = input("How many other players (1-5)? ").strip()
        if bots not in ("1", "2", "3", "4", "5"):
            print("Please enter between 1 and 5 other players.")
            continue

        Pig(name, int(bots)).play()


if __name__ == "__main__":
    main()
