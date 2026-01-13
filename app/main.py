from fastapi import FastAPI
from app.api.v1.router import api_router

app = FastAPI(
    title="Cartiva API",
    description="Backend de un sistema de compras online",
    version="0.1.0"
)

# Rutas principales
@app.get("/health")
def health_check():
    return {"status": "ok", "service": "Cartiva API"}

# API v1
app.include_router(api_router, prefix="/api/v1")
