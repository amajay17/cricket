from fastapi import APIRouter
from app.database import predictions_collection

router = APIRouter()

@router.get("/live-match")
async def get_live_match():

    # Get latest 30 ball predictions
    docs = list(
        predictions_collection
        .find({"match_id": "test_match_001"})
        .sort("generated_at", 1)
    )

    if not docs:
        return {
            "message": "No data found"
        }

    latest = docs[-1]

    # Create chart history
    history = []

    for doc in docs:

        history.append({
            "over": f"{doc.get('over')}.{doc.get('ball')}",
            "probability": doc.get(
                "batting_team_win_percentage",
                0
            )
        })

    return {

        "match": {

            "team1": doc.get(
                "batting_team",
                "Team A"
            ),

            "team2": doc.get(
                "bowling_team",
                "Team B"
            ),

            "venue": "Live Stadium",

            "score": f"{latest.get('innings_runs', 0)}/{latest.get('innings_wickets', 0)}",

            "overs": latest.get("over", 0)

        },

        "current_probability": latest.get(
            "batting_team_win_percentage",
            0
        ),

        "history": history,

        "stats": {

            "current_rr": latest.get(
                "current_run_rate",
                0
            ),

            "required_rr": latest.get(
                "required_run_rate",
                0
            ),

            "target": latest.get(
                "target",
                0
            )

        },

        "batters": [],

        "bowlers": [],

        "insights": [

            f"{latest.get('batting_team')} win probability is {latest.get('batting_team_win_percentage')}%",

            f"Required run rate is {latest.get('required_run_rate')}"

        ]

    }