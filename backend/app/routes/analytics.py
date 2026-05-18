from fastapi import APIRouter

from app.database import matches_collection_3
from app.services.analytics_service import calculate_momentum

router = APIRouter()


@router.get("/momentum")
def get_momentum():

    match = matches_collection_3.find_one()

    if not match:
        return []

    over_scores = match.get("over_scores", [])

    momentum = calculate_momentum(over_scores)

    return momentum