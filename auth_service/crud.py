from models import Customer
from sqlalchemy.orm import Session
from passlib.hash import bcrypt

def create_customer(db: Session, first_name: str, last_name: str, province: str, email: str, phone: str, password: str):
    hashed = bcrypt.hash(password)
    customer = Customer(
        first_name=first_name,
        last_name=last_name,
        province=province,
        email=email,
        phone = phone,
        password_hash=hashed
    )
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer