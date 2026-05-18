def serialize_match(match) -> dict:

    return {
        "_id": str(match["_id"]),
        "team1": match["team1"],
        "team2": match["team2"],
        "venue": match["venue"],
        "score": match["score"],
        "overs": match["overs"],
        "target": match["target"],
        "current_rr": match["current_rr"],
        "required_rr": match["required_rr"],
        "win_probability": match["win_probability"]
    }