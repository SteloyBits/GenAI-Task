# Reference / checkpoint file — NOT a starter file to copy-paste from.
#
# This is what models.py should look like at the END of this topic's demo.

from sqlalchemy import Column, Integer, String, DECIMAL, Text, TIMESTAMP
from sqlalchemy.sql import func
from database import Base, engine


class Product(Base):
    __tablename__ = "products"

    id          = Column(Integer, primary_key=True, index=True)
    name        = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    price       = Column(DECIMAL(10, 2), nullable=False)
    category    = Column(String(100), nullable=True)
    stock       = Column(Integer, default=0)
    created_at  = Column(TIMESTAMP, server_default=func.now())

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    email = Column(String(50), nullable=False)
    phone = Column(String(20), nullable=True)
    city = Column(String(50), nullable=True)

if __name__ == '__main__':
    Base.metadata.create_all(bind=engine)
    print("Tables created Successfully")