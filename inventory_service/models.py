import uuid
from sqlalchemy import Column, String, Numeric, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Items(Base):
    __tablename__='items'

    id = Column(UUID(as_uuid = True), primary_key=True, default=uuid.uuid4)
    item = Column(String, nullable = False)
    category = Column(String, nullable = False)
    color = Column(String, nullable = False)
    cost = Column(Numeric, nullable = False)
    price = Column(Numeric, nullable = False)
    quantity = Column(Integer, nullable = False)