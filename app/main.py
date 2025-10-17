from fastapi import FastAPI
# 1. Import Base dari file database Anda
from .database import engine, Base 

# 2. Impor SEMUA file model Anda. Ini akan mendaftarkan semua tabel ke satu 'Base'
from .models import product_model, koreksi_model, order_model, receive_model

# 3. Impor semua router Anda
from .api import product_router, koreksi_router, order_router, receive_router, receive_report_router

# 4. Panggil create_all HANYA SATU KALI. 
# Ini akan membuat semua tabel yang terdaftar di Base dalam satu perintah.
Base.metadata.create_all(bind=engine)

# 5. Buat instance FastAPI
app = FastAPI(
    title="Inventory API",
    description="API untuk mengelola inventaris produk.",
    version="0.1.0"
)

# 6. Sertakan semua router Anda
app.include_router(product_router.router, prefix="/api/v1")
app.include_router(koreksi_router.router, prefix="/api/v1")
app.include_router(order_router.router, prefix="/api/v1")
app.include_router(receive_router.router, prefix="/api/v1")
app.include_router(receive_report_router.router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"status": "Inventory API is running!"}