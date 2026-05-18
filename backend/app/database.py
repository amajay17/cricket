from pymongo import MongoClient

# -----------------------------------
# MONGODB CONNECTION
# -----------------------------------

MONGO_URI = (
    "mongodb+srv://jaye125:Chuti2001@cricket.0rodcwj.mongodb.net/"
    "cricket_prediction?retryWrites=true&w=majority&appName=Cricket"
)

# -----------------------------------
# CONNECT CLIENT
# -----------------------------------

client = MongoClient(MONGO_URI)

# -----------------------------------
# DATABASE
# -----------------------------------

db = client["cricket_prediction"]

# -----------------------------------
# COLLECTIONS
# -----------------------------------

matches_collection_1 = db["matches"] 

matches_collection_2 = db["live_matches"]

matches_collection_3 = db["match_analysis"]

predictions_collection = db["prediction_result"]