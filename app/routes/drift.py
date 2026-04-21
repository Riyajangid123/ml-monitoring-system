from fastapi import APIRouter
from app.services.drift_service import check_drift

router = APIRouter()

@router.get("/check-drift")
def drift():
    return check_drift()