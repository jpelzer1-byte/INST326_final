def player_choose_card(hand):

    print("This is your current hand:")

    for index in range(len(hand)):
        card = hand[index]
        print(f"{index + 1}. {card["rank"]} of {card["suit"]}")

    while True:
        choice = input("Pick a card to pass (1-4): ")