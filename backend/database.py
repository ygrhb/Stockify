import os # odczytujemy zmienne środowiskowe za pomocą modułu OS
from dotenv import load_dotenv # python nie wczytuje automatycznie zawartości pliku .env; dlatego zainstalowaliśmy python-dotenv
from sqlalchemy import URL
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv() # wczytuje zmienne z pliku .env do środowiska procesu
username = os.getenv("POSTGRES_USER")  # os.getenv() pozwala pobrać wartości zmiennych z pliku .env
password = os.getenv("POSTGRES_PASSWORD")
database = os.getenv("POSTGRES_DB")

database_url = URL.create(
    drivername="postgresql+psycopg",
    username=username,
    password=password,
    host="localhost",
    port=5432,
    database=database
)

engine = create_engine(database_url) # Engine jest głównym elementem SQLAlchemy odpowiedzialnym za zarządzanie połączeniami z bazą danych

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

# database.py (odczyt zmiennych z .env) ===> URL.create() (Informacje potrzebne do połączenia) ===> Engine (Zarządzanie połączeniami) ===> PostgreSQL (localhost:5432)

def get_db():
    session = SessionLocal()

    try:
        yield session
    finally:
        session.close()
