from fastapi import APIRouter, Depends, HTTPException, Request
from ...application.use_cases.order_service import OrderService
from ...core.dependencies import get_order_repository, get_product_repository, get_cart_repository
from uuid import UUID

router = APIRouter(prefix="/webhooks", tags=["Webhooks"])

def get_order_service(
    order_repo = Depends(get_order_repository),
    product_repo = Depends(get_product_repository),
    cart_repo = Depends(get_cart_repository)
) -> OrderService:
    return OrderService(order_repo, product_repo, cart_repo)

@router.post("/payment-callback")
async def payment_webhook(
    request: Request,
    service: OrderService = Depends(get_order_service)
):
    try:
        payload = await request.json()
        order_id_str = payload.get("order_id")
        status = payload.get("status")
        
        if not order_id_str or not status:
            raise HTTPException(status_code=400, detail="Invalid payload")
            
        order_id = UUID(order_id_str)
        
        # Ödeme başarılıysa
        if status.upper() == "SUCCESS":
            await service.order_repo.update_status(order_id, "PAID")
        elif status.upper() == "FAILED":
            await service.order_repo.update_status(order_id, "CANCELLED")
            
        return {"status": "received"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
