from beanie import Document, Indexed
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from decimal import Decimal

class CartItemDocument(BaseModel):
    product_id: str
    variation_id: str
    quantity: int
    unit_price: Decimal

class CartDocument(Document):
    session_id: Indexed(str, unique=True)
    user_id: Optional[str] = None
    items: List[CartItemDocument] = []
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "carts"
