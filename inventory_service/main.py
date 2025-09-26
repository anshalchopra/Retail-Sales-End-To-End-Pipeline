from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from models import Base, Items
from crud import add_item, add_stock, sell_item, remove_item
from config import DATABASE_URL

# --- DB setup ---
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)

# --- FastAPI app ---
app = FastAPI()

# --- Schemas ---
class ItemsAdd(BaseModel):
    item: str
    category: str
    color: str
    cost: float
    price: float
    quantity: int

class QuantityChange(BaseModel):
    item: str
    category: str
    color: str
    quantity: int

class ItemsRemove(BaseModel):
    item: str
    category: str
    color: str

# --- Dependency ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Routes ---
@app.post("/items")
def create_item(item: ItemsAdd, db: Session = Depends(get_db)):
    # check if already exists
    existing = (
        db.query(Items)
        .filter_by(item=item.item, category=item.category, color=item.color)
        .first()
    )
    if existing:
        raise HTTPException(status_code=400, detail="Item already exists")

    db_item = add_item(
        db=db,
        item=item.item,
        category=item.category,
        color=item.color,
        cost=item.cost,
        price=item.price,
        quantity=item.quantity,
    )
    return db_item


@app.put("/items/add-stock")
def increase_stock(data: QuantityChange, db: Session = Depends(get_db)):
    try:
        db_item = add_stock(
            db=db,
            item=data.item,
            category=data.category,
            color=data.color,
            quantity=data.quantity,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return db_item


@app.put("/items/sell")
def sell_items(data: QuantityChange, db: Session = Depends(get_db)):
    try:
        db_item = sell_item(
            db=db,
            item=data.item,
            category=data.category,
            color=data.color,
            quantity=data.quantity,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return db_item


@app.delete("/items")
def delete_item(item: ItemsRemove, db: Session = Depends(get_db)):
    try:
        result = remove_item(
            db=db,
            item=item.item,
            category=item.category,
            color=item.color,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return result