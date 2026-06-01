from pydantic import BaseModel
from typing import List
from datetime import datetime
from decimal import Decimal

class ProductVariation(BaseModel):
    variation_id: str
    weight_grams: int
    price: Decimal
    stock: int
    sku: str

class Product(BaseModel):
    product_id: str
    name: str
    description: str
    category: str
    is_active: bool = True
    variations: List[ProductVariation]
    created_at: datetime
