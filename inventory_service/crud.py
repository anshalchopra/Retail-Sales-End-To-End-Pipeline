from models import Items
from sqlalchemy.orm import Session

def add_item(db: Session, item: str, category: str, color: str, cost: float, price: float, quantity: int):
    db_item = Items(
        item=item,
        category=category,
        color=color,
        cost=cost,
        price=price,
        quantity=quantity
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def add_stock(db: Session, item: str, category: str, color: str, quantity: int):
    db_item = (
        db.query(Items)
        .filter_by(item=item, category=category, color=color)
        .first()
    )
    if db_item is None:
        raise ValueError("Item Discontinued")
    db_item.quantity += quantity
    db.commit()
    db.refresh(db_item)
    return db_item


def sell_item(db: Session, item: str, category: str, color: str, quantity: int):
    db_item = (
        db.query(Items)
        .filter_by(item=item, category=category, color=color)
        .first()
    )
    if db_item is None:
        raise ValueError("Item Discontinued")
    if db_item.quantity <= 0:
        raise ValueError("Out of stock")

    db_item.quantity -= quantity
    db.commit()
    db.refresh(db_item)

    # optional: warn if stock is low
    if db_item.quantity <= 5:
        # could log a warning or return a flag
        print("Warning: stock is low — order more soon")

    return db_item


def remove_item(db: Session, item: str, category: str, color: str):
    db_item = (
        db.query(Items)
        .filter_by(item=item, category=category, color=color)
        .first()
    )
    if db_item is None:
        raise ValueError("Item not found")

    db.delete(db_item)
    db.commit()
    # no refresh after delete — object is gone
    return {"status": "deleted", "item": item, "category": category, "color": color}