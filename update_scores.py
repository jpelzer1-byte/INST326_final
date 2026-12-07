def update_scores(scores, pig_name, round_num=1):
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
    
    print(f"Round {round_num} Over.")
    print(f"{pig_name} was the last to react and is the pig!")
    
    print("Current Scores: ")
    for name in scores:
        print(f" {name}: {scores[name]} points")
        
    return scores

if __name__ == "__main__":
    test_scores = {"Player": 0, "Bot 1": 0, "Bot 2": 0}
    print("Initial scores:", test_scores)
    
    updated = update_scores(test_scores, "Bot 2", round_num=1)