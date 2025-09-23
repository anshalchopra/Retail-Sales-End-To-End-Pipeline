from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from models import Base, Customer
from crud import create_customer
from pydantic import BaseModel
from config import DATABASE_URL

# DB setup
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI()

# Pydantic schema for request validation
class CustomerCreate(BaseModel):
    first_name: str
    last_name: str
    province: str
    email: str
    phone: str
    password: str

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Signup route
@app.post("/signup")
def signup(customer: CustomerCreate, db: Session = Depends(get_db)):
    # Check if email already exists
    existing = db.query(Customer).filter(Customer.email == customer.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_customer = create_customer(
        db, customer.first_name, customer.last_name, customer.province, customer.email, customer.phone, customer.password
    )
    return {"id": str(new_customer.id), "email": new_customer.email}