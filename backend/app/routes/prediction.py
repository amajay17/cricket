from fastapi import APIRouter
from app.database import predictions_collection

router = APIRouter()

@router.get("/live-predictions")
def get_live_predictions():

    data = list(
        predictions_collection.find(
            {},
            {"_id": 0}
        ).sort("created_at", -1).limit(20)
    )

    return data