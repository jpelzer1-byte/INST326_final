def save_round_log(scores, loser_name, round_num=1, filename="round_history.txt", max_points=5):
    """Append the round result to a log file and return True if someone is out."""
    
    points = scores[loser_name]
    status = "OUT" if points >= max_points else "IN"

    with open(filename, "a") as f:
        f.write(f"Round {round_num} - {loser_name}: {points}/{max_points} ({status})\n")

    if points >= max_points:
        print(f"{loser_name} reached {max_points} points and is out!")
        return True

    print(f"Round {round_num} logged for {loser_name}.")
    return False


if __name__ == "__main__":
    scores = {"Player": 2, "Bot 1": 5, "Bot 2": 1}
    is_out = save_round_log(scores, "Bot 1", round_num=1)
    print("Is out:", is_out)