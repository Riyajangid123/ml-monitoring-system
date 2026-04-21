from pipelines.train_pipeline import run_training_pipeline
from pipelines.evaluate import evaluate_model
from app.database.db import log_performance
from app.utils.logger import get_logger

logger = get_logger("train_service")

def train_model_service(target: str):
    try:
        logger.info("Training started")

        train_result = run_training_pipeline(target)
        logger.info("Model training completed")

        metrics = evaluate_model()
        logger.info(f"Model evaluation: {metrics}")

        log_performance(
            metrics["accuracy"],
            metrics["precision"],
            metrics["recall"],
            metrics["f1_score"]
            )
        logger.info("Performance logged to database")
        

        return {
            "message": "Model trained successfully",
            "details": train_result,
            "metrics": metrics
        }

    except Exception as e:
        logger.error("Training failed",str(e))
        return {
            "error": str(e)
        }
