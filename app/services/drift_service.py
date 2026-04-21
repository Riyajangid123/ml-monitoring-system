from app.utils.logger import get_logger
import pandas as pd
import os
from monitoring.drift_report import generate_drift_report
from app.database.db import log_drift
from app.services.retrain_service import retrain_model

logger = get_logger("drift_service")

REFERENCE_PATH = "data/reference/reference.csv"
CURRENT_PATH = "data/current/current.csv"
REPORT_PATH = "reports/drift.html"


def check_drift():
    try:

        logger.info("Drift detection started")

        if not os.path.exists(REFERENCE_PATH):
            logger.error("Reference data missing")
            return {"error": "Please upload reference data first"}

        if not os.path.exists(CURRENT_PATH):
            logger.error("Current data missing")
            return {"error": "Please upload current data or run prediction first"}

        ref = pd.read_csv(REFERENCE_PATH)
        curr = pd.read_csv(CURRENT_PATH)

        logger.info(f"Reference shape: {ref.shape}, Current shape: {curr.shape}")

        drift = generate_drift_report(ref, curr, REPORT_PATH)

        logger.info(f"Drift result: {drift}")

        log_drift(drift)

        if drift:
            logger.info("Drift detected → triggering retraining")
            retrain_result = retrain_model()

            return {
                "drift_detected": True,
                "retrained": True,
                "retrain_result": retrain_result
            }

        return {
            "drift_detected": False,
            "retrained": False
        }
    

    except Exception as e:
        logger.error(f"Drift detection failed: {str(e)}")
        return {"error": str(e)}