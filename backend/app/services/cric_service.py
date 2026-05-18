import requests

API_KEY = "446eb5b9-5f44-4788-8c54-e638c0b571f6"

BASE_URL = "https://api.cricapi.com/v1"


# -----------------------------------
# LIVE MATCHES
# -----------------------------------

def get_live_matches():

    url = f"{BASE_URL}/currentMatches?apikey={API_KEY}&offset=0"

    response = requests.get(url)

    return response.json()


# -----------------------------------
# RECENT MATCHES
# -----------------------------------

def get_recent_matches():

    url = f"{BASE_URL}/matches?apikey={API_KEY}&offset=0"

    response = requests.get(url)

    return response.json()


# -----------------------------------
# SCORECARD
# -----------------------------------

def get_match_scorecard(match_id):

    url = f"{BASE_URL}/match_scorecard?apikey={API_KEY}&id={match_id}"

    response = requests.get(url)

    return response.json()