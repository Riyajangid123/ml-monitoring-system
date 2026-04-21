from app.utils.logger import get_logger
import pandas as pd
import joblib
import json
from pipelines.preprocess import create_pipeline

logger = get_logger("retrain_service")

CURRENT_PATH = "data/current/current.csv"
MODEL_PATH = "app/models/model.pkl"
SCHEMA_PATH = "app/models/schema.json"


def retrain_model():
    try:
        logger.info("Retraining started")

        df = pd.read_csv(CURRENT_PATH)

        with open(SCHEMA_PATH, "r") as f:
            schema = json.load(f)

        target = schema["target"]

        model, _, _ = create_pipeline(df, target)

        X = df.drop(columns=[target])
        y = df[target]

        model.fit(X, y)

        joblib.dump(model, MODEL_PATH)

        logger.info("Retraining completed")

        return {"message": "Model retrained successfully"}

    except Exception as e:
        logger.error(f"Retraining failed: {str(e)}")
        return {"error": str(e)}