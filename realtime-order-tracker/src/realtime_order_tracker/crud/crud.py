from sqlalchemy.orm import Session
from . import models, schemas
import math


def create_order(db: Session, order: schemas.OrderCreate):
    """Create a new order in the database."""
    db_order = models.Order(**order.dict())
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def get_order(db: Session, order_id: int):
    """Retrieve an order by its ID."""
    return db.query(models.Order).filter(models.Order.id == order_id).first()