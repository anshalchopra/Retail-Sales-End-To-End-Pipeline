import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Integer, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Sales(Base):
    __tablename__ = 'sales'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    item_id = Column(UUID(as_uuid=True), ForeignKey("items.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    discount = Column(Numeric, nullable=False)
    cost = Column(Numeric, nullable=False)
    price = Column(Numeric, nullable=False)
    cust_id = Column(UUID(as_uuid=True), ForeignKey("customers.id")),
    transaction_type = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)