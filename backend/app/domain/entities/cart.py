from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from decimal import Decimal
from uuid import UUID

class CartItem(BaseModel):
    product_id: str
    variation_id: str
    quantity: int
    unit_price: Decimal

class Cart(BaseModel):
    session_id: str
    user_id: Optional[UUID] = None
    items: List[CartItem] = []
    updated_at: datetime

    @property
    def total_amount(self) -> Decimal:
        return sum(item.quantity * item.unit_price for item in self.items)
