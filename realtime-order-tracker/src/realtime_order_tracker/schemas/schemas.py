from pydantic import BaseModel, Field
from typing import Optional, List, Literal
from datetime import datetime


class Order(BaseModel):
    order_id: str = Field(..., description="Unique identifier for the order")
    user_id: str = Field(..., description="Unique identifier for the user who placed the order")
    amount: float = Field(..., description="Total amount of the order")
    timestamp: datetime = Field(..., description="Timestamp when the order was placed")
    status: Literal["pending", "shipped", "delivered", "cancelled"] = Field(..., description="Current status of the order", 
                        example="pending", 
                        enum=["pending", "shipped", "delivered", "cancelled"])
    


