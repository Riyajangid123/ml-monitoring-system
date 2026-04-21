from evidently import Report
from evidently.presets import ClassificationPreset
from evidently.pipeline.column_mapping import ColumnMapping
import os
import json

def generate_performance_report(ref, curr, target, prediction, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    column_mapping = ColumnMapping(
        target=target,
        prediction=prediction
    )

    report = Report(metrics=[ClassificationPreset()])
    report.run(
        reference_data=ref,
        current_data=curr,
        column_mapping=column_mapping  # ← use ColumnMapping object
    )

    result_dict = json.loads(report.items()[0].json())

    # Save as JSON
    json_path = path.replace(".html", ".json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(result_dict, f, indent=2)

    # Use result_dict directly instead of report.as_dict()
    metrics = result_dict.get("result", result_dict)

    return {
        "accuracy": metrics.get("accuracy"),
        "precision": metrics.get("precision"),
        "recall": metrics.get("recall"),
        "f1": metrics.get("f1")
    }