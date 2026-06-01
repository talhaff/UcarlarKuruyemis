from abc import ABC, abstractmethod
from typing import Optional, List
from uuid import UUID
from ..entities.order import Order

class OrderRepository(ABC):
    @abstractmethod
    async def get_by_id(self, order_id: UUID) -> Optional[Order]: pass
    
    @abstractmethod
    async def get_by_user_id(self, user_id: UUID) -> List[Order]: pass
    
    @abstractmethod
    async def create(self, order: Order) -> Order: pass
    
    @abstractmethod
    async def update_status(self, order_id: UUID, status: str) -> bool: pass
