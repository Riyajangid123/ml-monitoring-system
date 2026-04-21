from app.utils.logger import get_logger
import pandas as pd
import os

logger = get_logger("data_service")

REFERENCE_PATH = "data/reference/reference.csv"
CURRENT_PATH = "data/current/current.csv"

os.makedirs("data/reference", exist_ok=True)
os.makedirs("data/current", exist_ok=True)

def save_reference(file):
    try:
        df = pd.read_csv(file.file)
        df.to_csv(REFERENCE_PATH, index=False)

        logger.info(f"Reference data saved: {df.shape}")

        return {"message": "Reference data saved"}

    except Exception as e:
        logger.error(f"Saving reference failed: {str(e)}")
        return {"error": str(e)}

def save_current(file):
    try:
        df = pd.read_csv(file.file)
        df.to_csv(CURRENT_PATH, index=False)

        logger.info(f"Current data saved: {df.shape}")

        return {"message": "Current data saved"}

    except Exception as e:
        logger.error(f"Saving current failed: {str(e)}")
        return {"error": str(e)}