from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.ext.declarative import declarative_base


# Базовий клас для моделей, який буде використовуватися для створення таблиць у БД
Base = (declarative_base())

# Модель Contact представляє контакт у БД з полями:
class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    phone = Column(String(20), nullable=False)
    birthday = Column(Date, nullable=False)
    extra = Column(String(250), nullable=True)
