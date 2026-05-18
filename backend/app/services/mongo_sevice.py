from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb+srv://jaye125:Chuti2001@cricket.0rodcwj.mongodb.net/"
    "cricket_prediction?retryWrites=true&w=majority&appName=Cricket")

db = client["cricket_prediction"]

collection = db["live_predictions"]

history_collection = db["prediction_result"]

def save_prediction(match_data, probability):

    document = {
        "match": match_data["match"],
        "score": f'{match_data["runs"]}/{match_data["wickets"]}',
        "overs": match_data["overs"],
        "win_probability": probability,
        "timestamp": datetime.utcnow()
    }

    collection.delete_many({})

    collection.insert_one(document)

    history_collection.insert_one({
        "over": match_data["overs"],
        "probability": probability,
        "timestamp": datetime.utcnow()
    })

def get_latest_prediction():

    latest = collection.find_one()

    history = list(
        history_collection.find(
            {},
            {"_id": 0}
        ).sort("timestamp", 1)
    )

    if latest:
        latest["_id"] = str(latest["_id"])
        latest["history"] = history

    return latest