from fastapi import FastAPI
from app.routes import data, train, drift, retrain, predict
from app.database.db import init_db

app = FastAPI(title="ML Monitoring System ")

app.include_router(data.router)
app.include_router(train.router)
app.include_router(drift.router)
app.include_router(retrain.router)
app.include_router(predict.router)

init_db()

@app.get("/")
def home():
    return {"message": "System Running"}
