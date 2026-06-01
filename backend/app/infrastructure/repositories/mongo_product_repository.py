from typing import Optional, List
from ...domain.repositories.product_repository import ProductRepository
from ...domain.entities.product import Product
from ..database.mongo_models.product import ProductDocument

class MongoProductRepository(ProductRepository):
    async def get_by_id(self, product_id: str) -> Optional[Product]:
        doc = await ProductDocument.find_one({"product_id": product_id})
        return Product(**doc.model_dump()) if doc else None
    
    async def get_all_active(self) -> List[Product]:
        docs = await ProductDocument.find({"is_active": True}).to_list()
        return [Product(**doc.model_dump()) for doc in docs]
    
    async def create(self, product: Product) -> Product:
        doc = ProductDocument(**product.model_dump())
        await doc.insert()
        return product
        
    async def decrease_stock(self, product_id: str, variation_id: str, amount: int) -> bool:
        # Atomic operation avoiding race condition
        result = await ProductDocument.find_one({
            "product_id": product_id, 
            "variations.variation_id": variation_id, 
            "variations.stock": {"$gte": amount}
        }).update({"$inc": {"variations.$.stock": -amount}})
        return result.modified_count > 0
