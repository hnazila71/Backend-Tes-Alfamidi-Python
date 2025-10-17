from pydantic import BaseModel
from datetime import date
from pydantic import computed_field

# Schema untuk data yang diinput oleh user untuk memulai proses order
# Sesuai form, kita hanya butuh tanggal.
class OrderProcess(BaseModel):
    TGL_ORDER: date

# Schema untuk menampilkan detail order yang berhasil dibuat (respons API)
class Order(BaseModel):
    NO_FAKTUR: str
    TGL_ORDER: date
    PLU: int
    QTY: int
    HARGA: int
    STATUS_REC: str

    # Konfigurasi agar bisa membaca data dari objek SQLAlchemy
    class Config:
        from_attributes = True
        
class OrderDetail(Order): # Mewarisi field dari schema Order
    DESCP: str

class OrderReport(BaseModel):
    NO_FAKTUR: str
    TGL_ORDER: date
    PLU: int
    DESCP: str
    QTY: int
    HARGA: int

    @computed_field
    @property
    def TOTAL(self) -> int:
        return self.QTY * self.HARGA