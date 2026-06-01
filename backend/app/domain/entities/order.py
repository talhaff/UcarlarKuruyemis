from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from uuid import UUID
from enum import Enum
from decimal import Decimal

class OrderStatus(str, Enum):
    PENDING = "PENDING"
    PAID = "PAID"
    SHIPPED = "SHIPPED"
    CANCELLED = "CANCELLED"

class OrderItem(BaseModel):
    id: UUID
    product_id: str
    variation_id: str
    quantity: int
    unit_price: Decimal
    total_price: Decimal

class Order(BaseModel):
    id: UUID
    user_id: UUID
    status: OrderStatus
    total_amount: Decimal
    payment_id: Optional[str] = None
    items: List[OrderItem]
    created_at: datetime
