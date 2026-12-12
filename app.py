from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Inventory Service", version="1.0.0")
STOCK = {"sku-100": 20, "sku-200": 5}

class ReservationRequest(BaseModel):
    product_id: str
    quantity: int

class ReleaseRequest(BaseModel):
    product_id: str
    quantity: int

@app.get("/health")
def health():
    return {"service": "inventory", "status": "ok"}

@app.post("/reservations")
def reserve(payload: ReservationRequest):
    available = STOCK.get(payload.product_id, 0)
    if payload.quantity <= 0:
        raise HTTPException(status_code=400, detail="quantity must be positive")
    if available < payload.quantity:
        raise HTTPException(status_code=409, detail="insufficient stock")
    STOCK[payload.product_id] = available - payload.quantity
    return {"product_id": payload.product_id, "reserved": payload.quantity, "remaining": STOCK[payload.product_id]}

@app.post("/reservations/release")
def release(payload: ReleaseRequest):
    if payload.quantity <= 0:
        raise HTTPException(status_code=400, detail="quantity must be positive")
    STOCK[payload.product_id] = STOCK.get(payload.product_id, 0) + payload.quantity
    return {
        "product_id": payload.product_id,
        "released": payload.quantity,
        "available": STOCK[payload.product_id],
    }
