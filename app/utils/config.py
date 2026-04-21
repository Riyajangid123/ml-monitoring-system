import json

SCHEMA_PATH="app/models/schema.json"

class Config:
    def __init__(self):
        self.schema = self.load_schema()

    def load_schema(self):
        try:
            with open(SCHEMA_PATH, "r") as f:
                return json.load(f)
        except Exception as e:
            raise Exception(f"Error loading schema: {e}")

    @property
    def target_column(self):
        return self.schema.get("target")