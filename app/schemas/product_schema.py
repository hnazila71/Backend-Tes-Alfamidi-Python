from pydantic import BaseModel
from datetime import date
from enum import Enum

# Enum untuk memastikan nilai TAG_PRODUK hanya diisi F, B, atau D
class TagProduk(str, Enum):
    paling_laku = 'F'
    laku_sedang = 'B'
    non_aktif = 'D'

# Schema dasar yang berisi field-field yang diinput oleh user
class ProductBase(BaseModel):
    PLU: int
    DESCP: str
    HARGA_BELI: int
    HARGA_JUAL: int
    MIN_ORDER: int
    MIN_STOK: int
    MAX_STOK: int
    TAG_PRODUK: TagProduk # Validasi otomatis menggunakan Enum di atas

# Schema yang digunakan saat MEMBUAT produk baru
class ProductCreate(ProductBase):
    pass # Mewarisi semua field dari ProductBase

# Schema yang digunakan untuk menampilkan data produk (respons dari API)
class Product(ProductBase):
    STOK: int
    TANGGAL_BUAT: date

    # Konfigurasi ini penting!
    # Memberitahu Pydantic untuk membaca data dari model SQLAlchemy
    class Config:
        from_attributes = True