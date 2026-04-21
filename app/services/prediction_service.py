import pandas as pd
import joblib
import os
from app.utils.logger import get_logger

MODEL_PATH = "app/models/model.pkl"
CURRENT_DATA_PATH = "data/current/current.csv"
PREDICTIONS_LOG_PATH = "data/current/predictions_log.csv"

logger = get_logger("prediction_service")


def predict_data(file):
    try:
        logger.info("Prediction started")

        if not os.path.exists(MODEL_PATH):
            logger.error("Model not found")
            return {"error": "Model not found. Train model first."}

        model = joblib.load(MODEL_PATH)
        logger.info("Model loaded")

        df = pd.read_csv(file.file)
        logger.info(f"Input data shape: {df.shape}")

        preds = model.predict(df)
        logger.info("Prediction completed")
        
        current_exists = os.path.exists(CURRENT_DATA_PATH) and os.path.getsize(CURRENT_DATA_PATH) > 0
        predictions_exists = os.path.exists(PREDICTIONS_LOG_PATH) and os.path.getsize(PREDICTIONS_LOG_PATH) > 0
        
        df.to_csv(CURRENT_DATA_PATH, mode="a", header=not current_exists, index=False)
        logger.info("Current data updated")
        
        pred_df = df.copy()
        pred_df["prediction"] = preds
        pred_df.to_csv(PREDICTIONS_LOG_PATH, mode="a", header=not predictions_exists, index=False)
        logger.info("Predictions logged")

        return {
            "predictions": preds.tolist()
        }

    except Exception as e:
        logger.error(f"Prediction failed: {str(e)}")
        return {"error": str(e)}


def predict_json_data(data: dict):
    try:
        logger.info("Prediction started (JSON)")

        if not os.path.exists(MODEL_PATH):
            logger.error("Model not found")
            return {"error": "Model not found. Train model first."}

        model = joblib.load(MODEL_PATH)
        logger.info("Model loaded")

        df = pd.DataFrame([data])
        logger.info(f"Input data: {data}")

        preds = model.predict(df)
        logger.info(f"Prediction result: {preds.tolist()}")

    
        current_exists = os.path.exists(CURRENT_DATA_PATH) and os.path.getsize(CURRENT_DATA_PATH) > 0
        predictions_exists = os.path.exists(PREDICTIONS_LOG_PATH) and os.path.getsize(PREDICTIONS_LOG_PATH) > 0
        
        df.to_csv(CURRENT_DATA_PATH, mode="a", header=not current_exists, index=False)
        logger.info("Current data updated")
        
        pred_df = df.copy()
        pred_df["prediction"] = preds
        pred_df.to_csv(PREDICTIONS_LOG_PATH, mode="a", header=not predictions_exists, index=False)
        logger.info("Predictions logged")

        return {
            "prediction": preds.tolist()
        }

    except Exception as e:
        logger.error(f"Prediction failed: {str(e)}")
        return {"error": str(e)}