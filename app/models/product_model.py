from sqlalchemy import Column, Integer, String, Date, func
from ..database import Base

class Product(Base):
    __tablename__ = "TB_MS_PRODUK"

    PLU = Column(Integer, primary_key=True, index=True)
    DESCP = Column(String(50))
    STOK = Column(Integer, default=0)
    HARGA_BELI = Column(Integer)
    HARGA_JUAL = Column(Integer)
    MIN_ORDER = Column(Integer)
    MIN_STOK = Column(Integer)
    MAX_STOK = Column(Integer)
    TAG_PRODUK = Column(String)
    TANGGAL_BUAT = Column(Date, default=func.now())