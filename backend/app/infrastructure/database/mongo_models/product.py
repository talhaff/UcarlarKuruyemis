from beanie import Document, Indexed
from pydantic import BaseModel, Field
from typing import List
from datetime import datetime
from decimal import Decimal

class ProductVariationDocument(BaseModel):
    variation_id: str
    weight_grams: int
    price: Decimal
    stock: int
    sku: str

class ProductDocument(Document):
    name: Indexed(str)
    description: str
    category: Indexed(str)
    is_active: bool = True
    variations: List[ProductVariationDocument] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "products"
