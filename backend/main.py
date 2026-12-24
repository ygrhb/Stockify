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

from pydantic import BaseModel

app = FastAPI()
products = ["Milk", "Chocolate", "Chips"]

@app.get("/")
def get_home():
    return {
        "name": "Stockify",
        "status": "running"
    }
    
@app.get("/products")
def get_products():
    return products

@app.get("/products/{product_id}")
def get_single_product(product_id: int):
    if (product_id < 0 or product_id >= len(products)):
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    
    return products[product_id] 
    

class Product(BaseModel): # klasa product dziedzicząca po basemodel
    name: str
    
@app.post("/products", status_code=201)
def add_product(product: Product):
        products.append(product.name)
        return products
        
@app.put("/products/{product_id}")
def change_product(product_id: int, product:Product):
    if product.name not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )
    products[product_id] = product.name
    return product
        
# Bez nawiasów klamrowych - w metodzie HTTP one informują FastAPI, że product_id jest dynamicznym elementem ścieżki; w funkcji python tworzy zbiór; set
# Dekorator @app.get() przypisuje bezpośrednio znajdującą się pod nim funkcję do określonej ŚCIEŻKI URL (np; / lub /products) i metody HTTP (POST,GET, itd) !!!!
