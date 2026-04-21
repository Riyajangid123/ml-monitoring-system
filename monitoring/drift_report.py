from evidently import Report
from evidently.presets import DataDriftPreset
import os
import json

def generate_drift_report(ref, curr, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    report = Report(metrics=[DataDriftPreset()])
    report.run(reference_data=ref, current_data=curr)

    result_dict = json.loads(report.items()[0].json())
    json_path = path.replace(".html", ".json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(result_dict, f, indent=2)


    drift = result_dict.get("dataset_drift", result_dict.get("share_of_drifted_columns", False))

    return drift