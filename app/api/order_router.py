from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List # Import List untuk response

from ..database import get_db
from ..controllers import order_controller
from ..schemas import order_schema

# Membuat instance router
router = APIRouter(
    prefix="/orders",      # Semua endpoint di sini akan diawali /orders
    tags=["Proses Order"]  # Grup untuk dokumentasi API
)

# Endpoint untuk memicu proses order barang
@router.post("/process", response_model=List[order_schema.Order])
def process_new_orders(order_data: order_schema.OrderProcess, db: Session = Depends(get_db)):
    # Panggil controller untuk melakukan semua logika
    created_orders = order_controller.process_order(db=db, order_data=order_data)
    return created_orders

@router.get("/{no_faktur}", response_model=List[order_schema.OrderDetail])
def get_order_details_by_no_faktur(no_faktur: str, db: Session = Depends(get_db)):
    orders = order_controller.get_orders_by_no_faktur(db, no_faktur=no_faktur)
    if not orders:
        raise HTTPException(
            status_code=404,
            detail=f"Tidak ada order yang ditemukan untuk No Faktur {no_faktur}"
        )
    return orders

@router.get("/", response_model=List[order_schema.OrderReport])
def get_all_orders_report(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    orders = order_controller.get_all_orders(db, skip=skip, limit=limit)
    return orders