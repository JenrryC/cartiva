from fastapi import APIRouter
from app.db.database import engine
from fastapi import APIRouter
from app.api.v1.auth import router as auth_router
from fastapi import Depends
from app.core.security import get_current_user

api_router = APIRouter()
api_router.include_router(auth_router)

@api_router.get("/db-check")
def db_check():
    try:
        engine.connect()
        return {"database": "connected"}
    except Exception as e:
        return {"database": "error", "detail": str(e)}

@api_router.get("/protected")
def protected_route(current_user: str = Depends(get_current_user)):
    return {"message": f"Hola {current_user}, acceso autorizado"}