from sqlalchemy import Integer, String, Numeric
from sqlalchemy.orm import Mapped, mapped_column
from decimal import Decimal
from database import Base


# PYTHON; int, SQLAlchemy; Integer, PostgreSQL; INTEGER
# PYTHON; str, SQLAlchemy; String(100), PostgreSQL; VARCHAR(100)
# PYTHON; str, SQLAlchemy; Text, PostgreSQL; TEXT
# PYTHON; float, SQLAlchemy; Float, PostgreSQL; Typ zmiennoprzecinkowy
# PYTHON; decimal, SQLAlchemy; Numeric(10,2), PostgreSQL; NUMERIC(10,2)
# PYTHON; bool, SQLAlchemy; Boolean, PostgreSQL; BOOLEAN



# SQLAlchemy; id: Mapped[int] = mapped_column(Integer,primary_key=True)
# PostgreSQL; id INTEGER PRIMARY_KEY

class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(Integer, primary_key=True) # nullable=False
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str] = mapped_column(String(500), nullable=False)
    price: Mapped[Decimal] = mapped_column(Numeric(10,2), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    min_quantity: Mapped[int] = mapped_column(Integer, nullable=False)

# Numeric zamiast float ponieważ w aplikacji magazynowej przechowujemy ceny produktów; float może powodować niedokładności podczas obliczeń
# np; print(0.1+0.2) = 0.30000000000000004
# Wykorzystujemy Numeric(10,2); 10 - maksymalna liczba wszystkich cyfr, 2 - liczba cyfr po przecinku