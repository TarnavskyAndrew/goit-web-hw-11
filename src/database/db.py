from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os


# DATABASE_URL – це змінна середовища, яка містить URL для підключення до БД, або значення за замовчуванням, якщо змінна не встановлена
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:postgres@localhost:5432/contacts_db_hw_11")

engine = create_engine(DATABASE_URL)  # Створення двигуна для підключення до БД
# Фабрика сесій. Кожна HTTP-заявка отримає свою Session через Depends(get_db)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # Створення фабрики сесій для роботи з БД

# Depends
# Функція get_db – це залежність, яка повертає сесію з використанням фабрики SessionLocal
# Сесія закривається при виході з функції з використанням блоку finally
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



