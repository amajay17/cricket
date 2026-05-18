import requests
import pandas as pd
from typing import Dict, Optional

from pymongo import MongoClient
from datetime import datetime

from app.database import predictions_collection
from datetime import datetime

import os

class LiveCricketPredictor:
    """
    Complete integration: Cricket API → Databricks Model
    Returns win probabilities for BOTH teams.
    """
    
    def __init__(self, cricket_api_key: str, databricks_host: str, databricks_token: str):
        # Cricket API setup
        self.cricket_api_key = cricket_api_key
        self.cricket_api_url = "https://api.cricapi.com/v1"
        
        # Databricks model setup
        self.dbx_endpoint = f"{databricks_host.rstrip('/')}/serving-endpoints/cricket-win-probability/invocations"
        self.dbx_headers = {
            'Authorization': f'Bearer {databricks_token}',
            'Content-Type': 'application/json'
        }
        
        print("✓ Live Cricket Predictor initialized")
        print(f"  Cricket API: Ready")
        print(f"  Model Endpoint: Ready")
    
    def get_live_matches(self) -> list:
        """Fetch list of live T20 matches."""
        url = f"{self.cricket_api_url}/currentMatches"
        params = {'apikey': self.cricket_api_key, 'offset': 0}
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        if data.get('status') == 'success':
            matches = data.get('data', [])
            t20_matches = [m for m in matches if 'T20' in m.get('matchType', '')]
            return t20_matches
        return []
    
    def get_match_score(self, match_id: str) -> Optional[Dict]:
        """Fetch detailed score for a match."""
        url = f"{self.cricket_api_url}/match_info"
        params = {'apikey': self.cricket_api_key, 'id': match_id}
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        if data.get('status') == 'success':
            return data.get('data', {})
        return None
    
    def predict_match(self, match_id: str) -> Dict:
        """Get win probability for BOTH teams in a live match."""
        
        # Fetch match data
        match_data = self.get_match_score(match_id)
        if not match_data:
            return {'error': 'Failed to fetch match data'}
        
        # Parse score data
        score_data = match_data.get('score', [])
        if len(score_data) < 2:
            return {'error': 'Not enough innings data'}
        
        innings_1 = score_data[0]
        innings_2 = score_data[1]
        
        # Extract team names and values
        batting_team = innings_2.get('inning', 'Batting Team')
        bowling_team = innings_1.get('inning', 'Bowling Team')
        target = innings_1.get('r', 0) + 1
        innings_runs = innings_2.get('r', 0)
        innings_wickets = innings_2.get('w', 0)
        overs_str = innings_2.get('o', '0.0')
        
        # Parse overs
        try:
            overs_parts = str(overs_str).split('.')
            overs = int(overs_parts[0])
            balls = int(overs_parts[1]) if len(overs_parts) > 1 else 0
            balls_bowled = overs * 6 + balls
            overs_bowled = overs + (balls / 10)
        except:
            
            return {'error': 'Failed to parse overs'}
        
        # Calculate features
        balls_remaining = 120 - balls_bowled
        runs_to_get = target - innings_runs
        
        if balls_bowled == 0 or balls_remaining <= 0:
            return {'error': 'Invalid match state'}
        
        current_rr = innings_runs / overs_bowled if overs_bowled > 0 else 0
        required_rr = (runs_to_get / (balls_remaining / 6)) if balls_remaining > 0 else 0
        
        # Prepare model input
        data = {
            'Innings Runs': innings_runs,
            'Innings Wickets': innings_wickets,
            'Runs to Get': float(runs_to_get),
            'Balls Remaining': balls_remaining,
            'current_run_rate': current_rr,
            'required_run_rate': required_rr,
            'wickets_remaining': 10 - innings_wickets,
            'overs_bowled': overs_bowled,
            'run_rate_diff': current_rr - required_rr,
            'runs_scored_pct': (innings_runs / target * 100) if target > 0 else 0,
            'balls_consumed_pct': (balls_bowled / 120 * 100)
        }
        
        # Get prediction from model
        df = pd.DataFrame([data])
        payload = {'dataframe_split': df.to_dict(orient='split')}
        
        response = requests.post(self.dbx_endpoint, headers=self.dbx_headers,
                                json=payload, timeout=30)
        response.raise_for_status()
        
        # Extract BOTH probabilities
        predictions = response.json()['predictions'][0]
        prob_bowling_win = predictions[0]  # Index 0 = Bowling team wins
        prob_batting_win = predictions[1]  # Index 1 = Batting team wins
        
        batting_win_pct = prob_batting_win * 100
        bowling_win_pct = prob_bowling_win * 100
        confidence = abs(prob_batting_win - 0.5) * 200


        latest = self.mongo_service.get_latest_prediction()
        return {
            'match_id': match_id,
            'batting_team': batting_team,
            'bowling_team': bowling_team,
            'score': f"{innings_runs}/{innings_wickets}",
            'overs': overs_str,
            'target': target,
            'runs_to_get': runs_to_get,
            'balls_remaining': balls_remaining,
            'required_run_rate': round(required_rr, 2),
            # BOTH team probabilities
            'batting_team_win_pct': round(batting_win_pct, 2),
            'bowling_team_win_pct': round(bowling_win_pct, 2),
            'confidence': round(confidence, 2),
            # Legacy fields for compatibility
            'win_percentage': round(batting_win_pct, 2),
            'loss_percentage': round(bowling_win_pct, 2),


             "batters": latest.get("batters", []),

        "bowlers": latest.get("bowlers", [])
        }
     


if __name__ == "__main__":
    
    print("🏏 LIVE CRICKET PREDICTOR - BOTH TEAMS WIN PROBABILITY")
    
    
    # CONFIGURATION
    CRICKET_API_KEY = "446eb5b9-5f44-4788-8c54-e638c0b571f6"  # Your API key
    DATABRICKS_HOST = "https://dbc-9a82f450-363d.cloud.databricks.com"
    DATABRICKS_TOKEN = os.getenv("DATABRICKS_TOKEN")
    
    if "YOUR" in DATABRICKS_TOKEN:
        print("\n⚠️  Please set your Databricks token!")
        print("\n1. Go to: User Settings > Developer > Access Tokens")
        print("2. Generate new token")
        print("3. Replace YOUR_DATABRICKS_TOKEN in this script")
        exit(1)
    
    # Initialize
    predictor = LiveCricketPredictor(
        cricket_api_key=CRICKET_API_KEY,
        databricks_host=DATABRICKS_HOST,
        databricks_token=DATABRICKS_TOKEN
    )
    
    # Get live matches
    print("\nFetching live matches...")
    matches = predictor.get_live_matches()
    
    if matches:
        print(f"\nFound {len(matches)} live T20 matches:\n")
        for i, match in enumerate(matches, 1):
            print(f"{i}. {match.get('name')} (ID: {match.get('id')})")
        
        # Predict first match
        match_id = matches[0].get('id')
        print(f"\n{'='*70}")
        print(f"PREDICTING: {matches[0].get('name')}")
        print(f"{'='*70}")
        
        result = predictor.predict_match(match_id)
        
        if 'error' not in result:
            print(f"\n{result['batting_team']}: {result['score']} ({result['overs']} overs)")
            print(f"Target: {result['target']}")
            print(f"Required: {result['runs_to_get']} runs from {result['balls_remaining']} balls")
            print(f"Required RR: {result['required_run_rate']}")
            print(f"\n{'='*70}")
            print(f"🏏 {result['batting_team']} WIN PROBABILITY: {result['batting_team_win_pct']}%")
            print(f"⚾ {result['bowling_team']} WIN PROBABILITY: {result['bowling_team_win_pct']}%")
            print(f"{'='*70}")
            print(f"\n✨ Confidence: {result['confidence']}%")
        else:
            print(f"\n❌ Error: {result['error']}")
    else:
        print("\nNo live matches found")
    
    
    print("✓ Complete! Track probabilities ball-by-ball.")
    