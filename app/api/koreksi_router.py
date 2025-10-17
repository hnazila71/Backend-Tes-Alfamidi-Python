from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..controllers import koreksi_controller
from ..schemas import koreksi_schema

# Membuat instance router
router = APIRouter(
    prefix="/koreksi",    # Semua endpoint di sini akan diawali /koreksi
    tags=["Koreksi Stok"] # Grup untuk dokumentasi API
)

# Endpoint untuk membuat transaksi koreksi stok baru
@router.post("/", response_model=koreksi_schema.Koreksi, status_code=201)
def create_stock_correction(koreksi: koreksi_schema.KoreksiCreate, db: Session = Depends(get_db)):
    # Cukup panggil controller untuk melakukan semua pekerjaan berat
    return koreksi_controller.create_koreksi(db=db, koreksi=koreksi)