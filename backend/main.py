from fastapi import FastAPI
from fastapi import FastAPI, HTTPException # Pozwala nam zwrócić określony kod błędu HTTP wraz z komunikatem
# 200 OK; Operacja zakończona pomyślnie
# 201 Created; Utworzono zasób
# 204 No content; Sukces bez treści odpowiedzi
# 400 Bad request; Nieprawidłowe żądanie
# 401 Unauthorized; Brak prawidłowego uwierzytelnienia
# 403 Forbidden; Brak uprawnień
# 404 Not found; Zasób nie istnieje
# 422 Unprocessable Content; Dane nie spełniają wymagań (np: abc zamiast liczby gdy jest int w funkcji)
# 500 Internal Server Error; Błąd serwera (np: Index Error)

from pydantic import BaseModel, Field # Pydantic pozwala nam określić dodatkowe ograniczenia z funkcji Field
# np; title: str = Field(min_length=1, max_length=100)
# gt; Greater Than - większe niż -> gt=0
# ge; Greater or Equal - większe lub równe -> ge=0
# lt; Less than - mniejsze niż -> lt=100
# le; Less or Equal - mniejsze lub równe -> le=100
# min_length; Minimalna długość -> min_length=1
# max_length; Maksymalna długość -> max_length=100
# !!! Jeżeli dane nie spełniają ograniczeń, FastAPI automatycznie zwróci kod 422. Nie musimy pisać HTTPException ani if/else


from fastapi import Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from database import get_db
from models import Product as ProductDB

app = FastAPI()
products = []

    
class ProductCreate(BaseModel): # dane przesyłane przez klienta podczas tworzenia produktu
    name: str = Field(min_length=1, max_length=100) # nazwa produktu
    description: str = Field(max_length=500) # opis produktu
    price: float = Field(gt=0) # cena jednostkowa
    quantity: int = Field(ge=0) # ilość w magazynie
    min_quantity: int = Field(ge=0) # minimalny stan magazynowy
    
class Product(ProductCreate): # klasa product dziedzicząca po ProductCreate; dane wpisane przez użytkownika + identyfikator generowany przez backend
    id: int

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Dekorator @app.get() przypisuje bezpośrednio znajdującą się pod nim funkcję do określonej ŚCIEŻKI URL (np; / lub /products) i metody HTTP (POST,GET, itd) !!!!

@app.get("/")
def get_home():
    return {
        "name": "Stockify",
        "status": "running"
    }

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    query = select(ProductDB) # Wykorzystujemy model ProductDB z models.py (tabele)
    result = db.scalars(query)
    return result.all()

# db: Session; Argument będący sesją SQLAlchemy
# Depends(get_db); Automatyczne dostarczanie sesji
# select(Book); Utworzenie zapytania SQL
# db.scalars(query); Wykonanie zapytania i pobranie obiektów ORM
# result.all(); Pobranie wszystkich wyników
# SELECT * FROM products; odpowiednik SQL

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
@app.get("/products/{product_id}")
def get_single_product(product_id: int, db: Session = Depends(get_db)):
    product = db.get(ProductDB, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product
# Bez nawiasów klamrowych - w metodzie HTTP one informują FastAPI, że product_id jest dynamicznym elementem ścieżki; w funkcji python tworzy zbiór; set
    
    
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------    
        
@app.post("/products", status_code=201)
def add_product(productc: ProductCreate, db: Session = Depends(get_db)):
    new_product = ProductDB(**productc.model_dump())

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product

# db.add; rejestruje nowy obiekt w sesji - rekord nie jest trwale zapisany
# db.commit; wykonuje potrzebne operacje SQL i zatwierdza operacje
# db.refresh; ponownie odczytuje aktualne dane obiektu z bazy, w tym wygenerowany identyfikator



#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    
    
 # FastAPI automatycznie pobiera dane klienta; productc
 # potem product przypisuje mu identyfikator, a products.append dodaje go do listy
 # productc ma obiekt, a ** w product rozpakowuje słownik jako argumenty nazwane np; {"name": "Apple", "description": "Test", price: 50, quantity: 3, min_quantity: 1} 
 # model_dump; przekształca obiekt modelu w słownik Pythona
 # odpowiednik,np; Product(id=next_id, name="Apple", description="..." itd)
    
        
@app.put("/products/{product_id}")
def change_product(product_id: int, product:ProductCreate, db: Session = Depends(get_db)):
    existing_product = db.get(ProductDB, product_id)
    
    if existing_product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
        
    existing_product.name = product.name
    existing_product.description = product.description
    existing_product.price = product.price
    existing_product.quantity = product.quantity
    existing_product.min_quantity = product.min_quantity
    
    db.commit()
    db.refresh(existing_product)
    return existing_product # Zwracamy produkt
        
        
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
        
    existing_product = next((p for p in products if p.id == product_id), None)
    
    if existing_product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
        
    products.remove(existing_product)
    return {"message": "Product deleted successfully"}


