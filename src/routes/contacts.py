from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from src.database.db import get_db
from src.repository import contacts as repository_contacts
from src.schemas import ContactCreate, ContactUpdate, ContactResponse


# contacts.py - модуль для роботи з контактами

# Створюємо роутер для контактів
router = APIRouter(prefix="/contacts", tags=["Contacts"])

# Шляхи для роботи з контактами
# Отримання списку контактів з пагінацією
# Query-параметри skip/limit беруться з URL: /api/contacts/?skip=0&limit=100
@router.get("/", response_model=List[ContactResponse])
def read_contacts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return repository_contacts.get_contacts(skip, limit, db)


@router.get("/{contact_id}", response_model=ContactResponse)
def read_contact(
    contact_id: int, db: Session = Depends(get_db)  # (Depends(get_db) → створює Session
):
    contact = repository_contacts.get_contact(contact_id, db) # Отримуємо контакт за ID
    if not contact:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Contact not found")
    return contact


@router.post("/", response_model=ContactResponse, status_code=status.HTTP_201_CREATED)
def create_contact(body: ContactCreate, db: Session = Depends(get_db)):
    # Тіло запиту (JSON) автоматично валідується в ContactCreate (Pydantic)
    return repository_contacts.create_contact(body, db)

@router.put("/{contact_id}", response_model=ContactResponse)
def update_contact(contact_id: int, body: ContactUpdate, db: Session = Depends(get_db)):
    contact = repository_contacts.update_contact(contact_id, body, db)
    if not contact:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Contact not found")
    return contact

@router.delete("/{contact_id}", response_model=ContactResponse)
def delete_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = repository_contacts.delete_contact(contact_id, db)
    if not contact:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Contact not found")
    return contact

@router.get("/search/", response_model=List[ContactResponse])
def search_contacts(q: str, db: Session = Depends(get_db)):
    # Query-параметр q обов'язковий: /api/contacts/search/?q=john
    return repository_contacts.search_contacts(q, db)

@router.get("/upcoming-birthdays/", response_model=List[ContactResponse])
def get_upcoming_birthdays(days: int = 7, db: Session = Depends(get_db)):
    # За замовчуванням 7 днів: /api/contacts/upcoming-birthdays/?days=7
    return repository_contacts.upcoming_birthdays(db, days)
