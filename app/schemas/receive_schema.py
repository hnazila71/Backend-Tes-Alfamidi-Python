from pydantic import BaseModel
from datetime import date
from typing import List
from pydantic import computed_field

# Schema untuk satu item barang yang diterima.
# Ini akan menjadi bagian dari form utama.
class ReceiveItemCreate(BaseModel):
    PLU: int
    QTY: int # Ini adalah QTY_REC
    HARGA_BELI: int

# Schema utama untuk data yang dikirim oleh user saat melakukan receiving.
# Sesuai form, isinya adalah No Faktur, Tanggal, dan daftar barang.
class ReceiveCreate(BaseModel):
    NO_FAKTUR: str
    TGL_RECEIVE: date
    items: List[ReceiveItemCreate] # Daftar barang yang diterima

# Schema untuk menampilkan detail data receive yang berhasil disimpan (respons API)
class Receive(BaseModel):
    id: int
    NO_FAKTUR: str
    TGL_RECEIVE: date
    PLU: int
    QTY: int
    HARGA_BELI: int

    class Config:
        from_attributes = True

class ReceiveReport(BaseModel):
    NO_FAKTUR: str
    TGL_ORDER: date | None = None
    TGL_RECEIVE: date
    PLU: int
    DESCP: str
    QTY_ORDER: int
    QTY_REC: int
    HARGA_BELI: int

    @computed_field
    @property
    def TOTAL(self) -> int:
        return self.QTY_REC * self.HARGA_BELI