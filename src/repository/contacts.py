from sqlalchemy.orm import Session
from datetime import date, timedelta
from typing import List, Optional
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from psycopg2.errors import UniqueViolation

from src.database.models import Contact
from src.schemas import ContactCreate, ContactUpdate


# Функції для роботи з контактами в БД

# Функція для отримання списку контактів з пагінацією
def get_contacts(skip: int, limit: int, db: Session) -> List[Contact]:
    return db.query(Contact).offset(skip).limit(limit).all()


# Функція для отримання контакту за ID
def get_contact(contact_id: int, db: Session) -> Optional[Contact]:
    return db.query(Contact).filter(Contact.id == contact_id).first()


# # Функції для створення, оновлення, видалення та пошуку контактів
# def create_contact(body: ContactCreate, db: Session) -> Contact:
#     contact = Contact(**body.model_dump()) # Створюємо об'єкт Contact з даних з Pydantic моделі
#     db.add(contact) # Додаємо контакт до сесії
#     db.commit() # Фіксуємо транзакцію, теперь контакт у БД
#     db.refresh(contact)  # Читає актуальні дані з БД до об'єкту
#     return contact


def create_contact(body: ContactCreate, db: Session) -> Contact:
    contact = Contact(**body.model_dump())
    db.add(contact)
    try:
        db.commit()
    except IntegrityError as e:
        db.rollback()
        # Перевіряємо унікальність email
        if isinstance(e.orig, UniqueViolation):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, detail="Email already exists"
            )
        raise
    db.refresh(contact)
    return contact


# Функція для оновлення контакту за ID
def update_contact(contact_id: int, body: ContactUpdate, db: Session) -> Optional[Contact]:
    contact = get_contact(contact_id, db)
    if contact:
        # Повна заміна (PUT): переносимо всі поля
        for field, value in body.model_dump().items():
            setattr(contact, field, value)
        db.commit()
        db.refresh(contact)
    return contact


# Функція для видалення контакту за ID
def delete_contact(contact_id: int, db: Session) -> Optional[Contact]:
    contact = get_contact(contact_id, db)
    if contact:
        db.delete(contact)
        db.commit()
    return contact


# Функція для пошуку контактів за запитом
def search_contacts(query: str, db: Session) -> List[Contact]:
    # ILIKE - реєстронезалежний пошук
    return db.query(Contact).filter(
        (Contact.first_name.ilike(f"%{query}%")) |  
        (Contact.last_name.ilike(f"%{query}%")) |
        (Contact.email.ilike(f"%{query}%"))  
    ).all()


# Функція для отримання контактів з найближчими днями народженнями
# перевірка ДР у найближчі N днів без урахування переходу року
def upcoming_birthdays(db: Session, days: int = 7) -> List[Contact]:
    today = date.today()
    end_date = today + timedelta(days=days)
    contacts = db.query(Contact).all()
    result = []
    for contact in contacts:
        birthday_this_year = contact.birthday.replace(year=today.year)
        if today <= birthday_this_year <= end_date:
            result.append(contact)
    return result
