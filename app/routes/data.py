from fastapi import APIRouter, UploadFile, File
from app.services.data_service import save_reference, save_current

router = APIRouter()

@router.post("/upload-reference")
async def upload_reference(file: UploadFile = File(...)):
    return save_reference(file)

@router.post("/upload-current")
async def upload_current(file: UploadFile = File(...)):
    return save_current(file)