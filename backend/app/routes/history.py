from fastapi import APIRouter
from bson import ObjectId

from app.database import matches_collection_1

router = APIRouter()


# RECENT MATCHES
@router.get("/recent-matches")
def recent_matches():

    matches = list(
        matches_collection_1
        .find()
        .sort("date", -1)
        .limit(20)
    )

    for match in matches:
        match["_id"] = str(match["_id"])

    return matches


# SEARCH MATCHES
@router.get("/search-matches")
def search_matches(query: str):

    matches = list(
        matches_collection_1.find({
            "$or": [
                {"team1": {"$regex": query, "$options": "i"}},
                {"team2": {"$regex": query, "$options": "i"}}
            ]
        }).limit(20)
    )

    for match in matches:
        match["_id"] = str(match["_id"])

    return matches


# MATCH DETAILS
@router.get("/match/{match_id}")
def match_details(match_id: str):

    match = matches_collection_1.find_one({
        "_id": ObjectId(match_id)
    })

    if not match:
        return {"error": "Match not found"}

    match["_id"] = str(match["_id"])

    return match