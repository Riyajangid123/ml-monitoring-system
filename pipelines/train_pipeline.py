import pandas as pd
import joblib
import json
import os
from sklearn.model_selection import train_test_split
from app.utils.logger import get_logger
from pipelines.preprocess import create_pipeline

logger = get_logger("train_pipeline")

REFERENCE_PATH = "data/reference/reference.csv"
MODEL_PATH = "app/models/model.pkl"
SCHEMA_PATH = "app/models/schema.json"


def run_training_pipeline(target: str):
    logger.info("Pipeline started")

    df = pd.read_csv(REFERENCE_PATH)

    if target not in df.columns:
        raise ValueError("Target column not found")

    
    X = df.drop(columns=[target])
    y = df[target]

    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Create pipeline
    model, num_cols, cat_cols = create_pipeline(df, target)

    
    model.fit(X_train, y_train)
    logger.info("Model training completed")

    
    os.makedirs("app/models", exist_ok=True)
    joblib.dump(model, MODEL_PATH)

   
    schema = {
        "target": target,
        "num_cols": num_cols,
        "cat_cols": cat_cols,
        "features": list(X.columns)   
    }

    with open(SCHEMA_PATH, "w") as f:
        json.dump(schema, f)

    
    X_test[target] = y_test
    X_test.to_csv("data/reference/test.csv", index=False)

    logger.info("Pipeline completed")

    return {
        "message": "Training completed successfully",
        "model_path": MODEL_PATH
    }