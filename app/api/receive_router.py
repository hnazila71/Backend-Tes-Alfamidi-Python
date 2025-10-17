from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..controllers import receive_controller
from ..schemas import receive_schema

# Membuat instance router
router = APIRouter(
    prefix="/receives",      # Semua endpoint di sini akan diawali /receives
    tags=["Receiving Barang"] # Grup untuk dokumentasi API
)

# Endpoint untuk membuat transaksi receiving baru
@router.post("/", response_model=List[receive_schema.Receive], status_code=201)
def create_new_receive(receive_data: receive_schema.ReceiveCreate, db: Session = Depends(get_db)):
    # Panggil controller untuk melakukan semua pekerjaan
    return receive_controller.create_receive(db=db, receive_data=receive_data)