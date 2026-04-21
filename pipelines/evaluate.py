import pandas as pd
import joblib
import json
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from app.utils.logger import get_logger

logger = get_logger("evaluate")

MODEL_PATH = "app/models/model.pkl"
TEST_PATH = "data/reference/test.csv"


def evaluate_model():
    try:
        logger.info("Evaluation started")

        df = pd.read_csv(TEST_PATH)

        with open("app/models/schema.json", "r") as f:
            schema = json.load(f)

        target = schema["target"]

        X = df.drop(columns=[target])
        y = df[target]

        model = joblib.load(MODEL_PATH)
        logger.info("Model loaded")

        y_pred = model.predict(X)

        accuracy = accuracy_score(y, y_pred)
        precision = precision_score(y, y_pred, average="weighted")
        recall = recall_score(y, y_pred, average="weighted")
        f1 = f1_score(y, y_pred, average="weighted")

        logger.info(f"Accuracy: {accuracy}")

        return {
            "accuracy": round(accuracy, 4),
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1_score": round(f1, 4)
        }

    except Exception as e:
        logger.error(f"Evaluation failed: {str(e)}")
        return {"error": str(e)}