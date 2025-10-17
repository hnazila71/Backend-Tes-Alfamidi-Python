from sqlalchemy import Column, Integer, String, Date, func, ForeignKey, UniqueConstraint
from ..database import Base

class Order(Base):
    __tablename__ = "TB_TR_ORDER"

    id = Column(Integer, primary_key=True, index=True)
    NO_FAKTUR = Column(String, unique=True, index=True)  # Tambah unique=True
    TGL_ORDER = Column(Date)
    PLU = Column(Integer, ForeignKey("TB_MS_PRODUK.PLU"))
    QTY = Column(Integer)
    HARGA = Column(Integer)
    STATUS_REC = Column(String, default='P')  # P=Pending, T=Telah diterima
    TANGGAL_BUAT = Column(Date, default=func.now())