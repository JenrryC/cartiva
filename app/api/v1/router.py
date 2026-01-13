from fastapi import APIRouter
from app.db.database import engine

api_router = APIRouter()

@api_router.get("/db-check")
def db_check():
    try:
        engine.connect()
        return {"database": "connected"}
    except Exception as e:
        return {"database": "error", "detail": str(e)}
