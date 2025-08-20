import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, Table, Float
from sqlalchemy.orm import relationship
from realtime_order_tracker.database.database import Base

class Order(Base):
    __tablename__ = 'orders'

    id = Column(String, primary_key=True, index=True, description="Unique identifier for the order")
    user_id = Column(String, ForeignKey('users.id'), nullable=False, description="Unique identifier for the user who placed the order")
    amount = Column(Float, nullable=False, description="Total amount of the order")
    timestamp = Column(datetime, nullable=False, description="Timestamp when the order was placed")
    status = Column(String, nullable=False, description="Current status of the order")

    user = relationship("User", back_populates="orders")

class User(Base):
    __tablename__ = 'users'

    id = Column(String, primary_key=True, index=True, description="Unique identifier for the user")
    name = Column(String, nullable=False, description="Name of the user")
    email = Column(String, unique=True, nullable=False, description="Email address of the user")

    orders = relationship("Order", back_populates="user")


