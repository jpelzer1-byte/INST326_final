def show_leaderboard(scores):
    """Show players from lowest Pig score to highest."""

    if not scores:
        print("No scores yet.")
        return []

    ranked_players = sorted(scores, key=lambda name: scores[name])

    print("Leaderboard:")
    place = 1

    for name in ranked_players:
        points = scores[name]
        status = "OUT" if points >= 5 else "IN"
        print(place, "-", name, "-", points, "points -", status)
        place += 1

    return ranked_players


if __name__ == "__main__":
    scores = {"Jian": 2, "Bot 1": 5, "Bot 2": 1}
    show_leaderboard(scores)
