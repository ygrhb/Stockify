# schemas.py - Pydandic
# Definiuje strukture danych API
# Waliduje dane klienta
# Określa format odpowiedzi
# Dziedziczy po BaseModel


from pydantic import BaseModel, Field # Pydantic pozwala nam określić dodatkowe ograniczenia z funkcji Field
# np; title: str = Field(min_length=1, max_length=100)
# gt; Greater Than - większe niż -> gt=0
# ge; Greater or Equal - większe lub równe -> ge=0
# lt; Less than - mniejsze niż -> lt=100
# le; Less or Equal - mniejsze lub równe -> le=100
# min_length; Minimalna długość -> min_length=1
# max_length; Maksymalna długość -> max_length=100
# !!! Jeżeli dane nie spełniają ograniczeń, FastAPI automatycznie zwróci kod 422. Nie musimy pisać HTTPException ani if/else
from decimal import Decimal


class ProductCreate(BaseModel): # dane przesyłane przez klienta podczas tworzenia produktu
    name: str = Field(min_length=1, max_length=100) # nazwa produktu
    description: str = Field(max_length=500) # opis produktu
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2) # cena jednostkowa - Decimal; musi być zgodna z SQLAlchemy - maksymalnie 10 cyfr, maksymalnie 2 cyfry po przecinku
    quantity: int = Field(ge=0) # ilość w magazynie
    min_quantity: int = Field(ge=0) # minimalny stan magazynowy
    
class Product(ProductCreate): # klasa product dziedzicząca po ProductCreate; dane wpisane przez użytkownika + identyfikator generowany przez backend
    id: int