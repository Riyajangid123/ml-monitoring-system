from evidently import Report
from evidently.presets import DataSummaryPreset
import os
import json

def generate_data_quality_report(curr, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    report = Report(metrics=[DataQualityPreset()])

    report.run(current_data=curr)
    
    result_dict = json.loads(report.items()[0].json())
    json_path = path.replace(".html", ".json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(result_dict, f, indent=2)



    result = report.as_dict()

    summary = result["metrics"][0]["result"]

    return {
        "columns": summary.get("number_of_columns"),
        "rows": summary.get("number_of_rows"),
        "missing_values": summary.get("missing_cells"),
    }