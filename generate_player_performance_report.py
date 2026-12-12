def generate_player_performance_report(player_id, round_attempts):
    """
    This will analyze a player's performance across multiple rounds.

    Args:
        player_id (str): The ID of the player being analyzed.
        round_attempts (list[list[dict]]): Attempts organized by round.
            Each attempt contains player_id, status, and elapsed_seconds.

    Returns:
        dict: A performance report containing accuracy, answer counts,
            average response time, and strongest and weakest rounds.

    Raises:
        ValueError: If the player has no recorded attempts or response
            times are negative.
    """

    totals = {"correct": 0, "wrong": 0, "timed_out": 0}
    times = []
    rounds = []

    for number, attempts in enumerate(round_attempts, 1):
        results = {"correct": 0, "wrong": 0, "timed_out": 0}

        for attempt in attempts:
            if attempt["player_id"] != player_id:
                continue

            elapsed = attempt["elapsed_seconds"]
            if elapsed < 0:
                raise ValueError("Response time cannot be negative.")

            times.append(elapsed)
            status = attempt["status"]

            if status in results:
                results[status] += 1
                totals[status] += 1

        count = sum(results.values())
        if count:
            rounds.append({
                "round": number,
                "accuracy": results["correct"] / count * 100,
                "correct": results["correct"]
            })

    total = sum(totals.values())
    if not total:
        raise ValueError(f"No attempts found for {player_id}.")

    accuracy = totals["correct"] / total * 100

    rating = (
        "Excellent" if accuracy >= 90 else
        "Good" if accuracy >= 75 else
        "Average" if accuracy >= 50 else
        "Needs Improvement"
    )

    return {
        "player_id": player_id,
        "total_attempts": total,
        **totals,
        "accuracy": round(accuracy, 2),
        "average_response_time": round(sum(times) / len(times), 2),
        "strongest_round": max(rounds, key=lambda r: r["accuracy"], default=None),
        "weakest_round": min(rounds, key=lambda r: r["accuracy"], default=None),
        "rating": rating
    }