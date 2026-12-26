from sqlalchemy import text
from database import engine # database.py

with engine.connect() as connection:
    result = connection.execute(text("SELECT current_database()"))  # SQLAlchemy umożliwia wykonywanie zwykłych zapytań SQL bez korzystania z ORM; wykorzystujemy text oraz execute
    # engine.connect(); połączenie z bazą
    # text(); utworzenie wykonywalnego zapytania SQL
    # result.scalar() pobieranie pierwszej kolumny pierwszego rekordu
    print(result.scalar())