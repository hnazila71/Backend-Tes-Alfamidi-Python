from pydantic import BaseModel
from datetime import date

# Schema yang digunakan saat menerima data dari user untuk koreksi stok
class KoreksiCreate(BaseModel):
    PLU: int
    STOK_BARU: int
    TGL_KOREKSI: date

# Schema yang digunakan untuk menampilkan data dari database (respons API)
class Koreksi(BaseModel):
    id: int
    PLU: int
    QTY: int # Di database namanya QTY, merepresentasikan stok baru
    TGL_KOREKSI: date
    TANGGAL_BUAT: date

    # Konfigurasi agar bisa membaca data dari objek SQLAlchemy
    class Config:
        from_attributes = True