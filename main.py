from fastapi import FastAPI
from src.routes import contacts, health
from src.core.error_handlers import init_exception_handlers


# Створюємо додаток (ASGI-додаток на базі Starlette)
app = FastAPI(
    title="Contacts Service API",
    description="API for contact management: CRUD, search, birthdays.",
    version="1.0.0",
)

init_exception_handlers(app)  # Підключення глобальних хендлерів

# Підключаємо роутер із шляхами /api/contacts/...
app.include_router(contacts.router, prefix="/api")
# Підключаємо роутер із шляхами /system/health/
app.include_router(health.router, prefix="/system")


# uvicorn main:app --reload
# http://127.0.0.1:8000/docs


""" 
{
  "first_name": "Hello",
  "last_name": "Test_1",
  "email": "hello@example.com",
  "phone": "+380501112233",
  "birthday": "1991-10-05",
  "extra": "friend"
}

"""
