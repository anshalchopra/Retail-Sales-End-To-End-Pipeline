from models import Sales
import uuid
from sqlalchemy import Session
from datetime import datetime

def commit_sales(db: Session, item_id: uuid.UUID, quantity: int, discount: float, cost: float, price: float, cust_id: uuid.UUID):
    sales = Sales(
        item_id = item_id,
        quantity = quantity,
        discount = discount,
        cost = cost,
        price = price,
        cust_id = cust_id
    )
    db.add(sales)
    db.commit()
    db.refresh(sales)
    return sales


def returns(db: Session, id: uuid.UUID):
    sales = (
        db.query(Sales)
        .filter_by(id=id)
    )
    if sales is None:
        raise ValueError("Not Eligible for Refunds")
    else:
        add_transaction = Sales(
            item_id = sales.item_id,
            quantity = sales.quantity,
            discount = sales.discount,
            cost = sales.cost,
            price = sales.price,
            cust_id = sales.cust_id,
            transaction_type = "Return"
        )

        db.add(add_transaction)
        db.commit()
        db.refresh(add_transaction)
