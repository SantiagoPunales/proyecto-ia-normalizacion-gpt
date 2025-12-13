from fastapi import FastAPI
from controllers.normalize_controller import router as normalize_router

app = FastAPI(title="Proyecto IA - Normalización GPT", version="1.0.0")

app.include_router(normalize_router, prefix="/api", tags=["normalize"])
