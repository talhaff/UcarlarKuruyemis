from abc import ABC, abstractmethod
from typing import Optional
from ..entities.cart import Cart

class CartRepository(ABC):
    @abstractmethod
    async def get_by_session_id(self, session_id: str) -> Optional[Cart]: pass
    
    @abstractmethod
    async def save(self, cart: Cart) -> Cart: pass
    
    @abstractmethod
    async def delete(self, session_id: str) -> bool: pass
