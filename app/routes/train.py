from fastapi import APIRouter
from app.services.train_service import train_model_service
from pydantic import BaseModel

router = APIRouter()

class TrainRequest(BaseModel):
    target: str

@router.post("/train")
def train(target: str):
    return train_model_service(target)