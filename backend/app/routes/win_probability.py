from fastapi import APIRouter
from app.database import predictions_collection

router = APIRouter()

@router.get("/win_probability")
async def win_probability():

    latest = predictions_collection.find_one(
        sort=[("_id", -1)]
    )

    if not latest:
        return {
            "current_probability": 0,
            "history": []
        }

    return {
        "current_probability": latest.get("current_probability"),
        "history": latest.get("history", [])
    }