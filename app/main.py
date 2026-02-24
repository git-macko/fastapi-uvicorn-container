# in app/main.py, before app creation
import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

# app/main.py
from fastapi import FastAPI
from .api import router

app = FastAPI(title="Event Ingestion Service")
app.include_router(router)

@app.get("/health")
async def health():
    return {"status": "ok"}