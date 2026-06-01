from fastapi import APIRouter, Depends, HTTPException
from typing import List
from ...domain.entities.product import Product
from ...domain.repositories.product_repository import ProductRepository
from ...core.dependencies import get_product_repository

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/", response_model=List[Product])
async def list_products(repo: ProductRepository = Depends(get_product_repository)):
    return await repo.get_all_active()

@router.get("/{product_id}", response_model=Product)
async def get_product(product_id: str, repo: ProductRepository = Depends(get_product_repository)):
    product = await repo.get_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
