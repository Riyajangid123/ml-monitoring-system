from fastapi import APIRouter, UploadFile, File
from app.services.prediction_service import predict_data, predict_json_data

router = APIRouter()

# CSV prediction
@router.post("/predict")
async def predict(file: UploadFile = File(...)):
    return predict_data(file)


@router.post("/predict-json")
def predict_json(data: dict):
    return predict_json_data(data)