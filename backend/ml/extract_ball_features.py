import json
import pandas as pd

# Load merged T20I matches
input_file = r"C:\Users\USER\Desktop\final year project\backend\dataset\T20I.json"

with open(input_file, "r", encoding="utf-8") as file:
    matches = json.load(file)

dataset = []

# Process matches
for match in matches:

    try:

        info = match.get("info", {})

        teams = info.get("teams", [])

        if len(teams) < 2:
            continue

        outcome = info.get("outcome", {})
        winner = outcome.get("winner")

        # Skip no-result matches
        if winner is None:
            continue

        innings = match.get("innings", [])

        # Need 2 innings
        if len(innings) < 2:
            continue

        # FIRST INNINGS
        first_innings = innings[0]

        first_team = first_innings.get("team")

        first_overs = first_innings.get("overs", [])

        target = 0

        for over in first_overs:

            deliveries = over.get("deliveries", [])

            for ball in deliveries:

                runs = ball.get("runs", {}).get("total", 0)

                target += runs

        target += 1

        # SECOND INNINGS
        second_innings = innings[1]

        second_team = second_innings.get("team")

        second_overs = second_innings.get("overs", [])

        current_runs = 0
        wickets_lost = 0
        ball_number = 0

        # Ball-by-ball processing
        for over in second_overs:

            over_number = over.get("over", 0)

            deliveries = over.get("deliveries", [])

            for i, ball in enumerate(deliveries):

                ball_number += 1

                # Runs scored
                runs = ball.get("runs", {}).get("total", 0)

                current_runs += runs

                # Wickets
                wickets = ball.get("wickets", [])

                if wickets:
                    wickets_lost += len(wickets)

                # Overs
                overs_completed = over_number + ((i + 1) / 10)

                # Balls remaining
                balls_remaining = 120 - ball_number

                # Runs remaining
                runs_remaining = target - current_runs

                # Current RR
                current_rr = (
                    current_runs / (ball_number / 6)
                    if ball_number > 0 else 0
                )

                # Required RR
                required_rr = (
                    (runs_remaining * 6) / balls_remaining
                    if balls_remaining > 0 else 0
                )

                # Winner label
                winner_label = 1 if second_team == winner else 0

                row = {
                    "batting_team": second_team,
                    "bowling_team": first_team,
                    "current_runs": current_runs,
                    "wickets_lost": wickets_lost,
                    "overs": round(overs_completed, 1),
                    "balls_remaining": balls_remaining,
                    "target": target,
                    "runs_remaining": runs_remaining,
                    "current_rr": round(current_rr, 2),
                    "required_rr": round(required_rr, 2),
                    "winner": winner_label
                }

                dataset.append(row)

    except Exception as e:

        print("Error processing match:", e)

# Convert to dataframe
df = pd.DataFrame(dataset)

# Save CSV
output_file = r"C:\Users\USER\Desktop\final year project\backend\dataset\t20i_ball_by_ball.csv"

df.to_csv(output_file, index=False)

print("Dataset created successfully!")
print("Total rows:", len(df))

print(df.head())