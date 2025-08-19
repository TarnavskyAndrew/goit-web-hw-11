from fastapi import APIRouter


router = APIRouter(prefix="/health", tags=["System"])

# перевірка стану сервісу
@router.get("/")  
def healthchecker():
    return {"message": "Welcome to FastAPI Contacts API"}


