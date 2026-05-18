def calculate_momentum(over_scores):

    momentum = []

    total_runs = 0

    for i, score in enumerate(over_scores):

        total_runs += score

        momentum.append({
            "over": i + 1,
            "runs": total_runs
        })

    return momentum


def generate_insights(match):

    insights = []

    rr = match.get("current_rr", 0)

    req_rr = match.get("required_rr", 0)

    wickets = match.get("wickets", 0)

    if rr > req_rr:
        insights.append(
            "Batting team is ahead of required run rate."
        )

    if wickets <= 3:
        insights.append(
            "Bowling side has strong control over the game."
        )

    if rr > 10:
        insights.append(
            "High scoring momentum detected."
        )

    return insights