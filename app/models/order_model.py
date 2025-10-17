from sqlalchemy import Column, Integer, String, Date, func, ForeignKey
from ..database import Base

# Ganti nama class dari 'Receive' menjadi 'Order'
class Order(Base): 
    __tablename__ = "TB_TR_ORDER"

    NO_FAKTUR = Column(String, primary_key=True, index=True)
    TGL_ORDER = Column(Date)
    PLU = Column(Integer, ForeignKey("TB_MS_PRODUK.PLU"), primary_key=True)
    QTY = Column(Integer)
    HARGA = Column(Integer)
    STATUS_REC = Column(String(1), default='F')
    TANGGAL_BUAT = Column(Date, default=func.now())