from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

from .api.routers import product_router, cart_router, order_router, webhook_router

app = FastAPI(
    title="Uçarlar Kuruyemiş E-Ticaret API",
    description="Clean Architecture üzerine kurulu E-Ticaret Platformu API'si",
    version="1.0.0"
)

# CORS configuration for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(product_router.router, prefix="/api/v1")
app.include_router(cart_router.router, prefix="/api/v1")
app.include_router(order_router.router, prefix="/api/v1")
app.include_router(webhook_router.router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Uçarlar Kuruyemiş API çalışıyor"}
