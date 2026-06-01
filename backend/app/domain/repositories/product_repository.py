from abc import ABC, abstractmethod
from typing import Optional, List
from ..entities.product import Product

class ProductRepository(ABC):
    @abstractmethod
    async def get_by_id(self, product_id: str) -> Optional[Product]: pass
    
    @abstractmethod
    async def get_all_active(self) -> List[Product]: pass
    
    @abstractmethod
    async def create(self, product: Product) -> Product: pass
    
    @abstractmethod
    async def decrease_stock(self, product_id: str, variation_id: str, amount: int) -> bool: pass
