from fastapi import APIRouter
from app.services.retrain_service import retrain_model

router = APIRouter()

@router.get("/retrain")
def retrain():
    return retrain_model()