from pydantic import BaseModel, EmailStr, Field
from datetime import date
from typing import Optional


# Клас для базової моделі контакту
class ContactBase(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=25)
    last_name: str = Field(..., min_length=1, max_length=25)
    email: EmailStr
    phone: str = Field(
        ...,
        min_length=7,
        max_length=20,
        pattern=r"^\+?[0-9\-()\s]+$",
        examples=["+380671234567"],
    )
    birthday: date  # обязательное поле
    extra: Optional[str] = None


# Класи для створення, оновлення та відповіді на запити контактів
class ContactCreate(ContactBase):
    pass  # Використовуються поля, що і у базовому класі ContactBase

class ContactUpdate(ContactBase):
    pass

class ContactResponse(ContactBase):
    id: int 
    class Config:
        orm_mode = True # Дозволяє Пайдентик читати поля з ОРМ об'єктів
