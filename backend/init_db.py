from database import Base, engine
from models import Product



Base.metadata.create_all(bind=engine)
print("Database initialized successfully")

# docker compose exec db psql -U stockify -d stockify