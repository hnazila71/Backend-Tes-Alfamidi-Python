from sqlalchemy import Column, Integer, String, Date, func, ForeignKey
from ..database import Base

class Receive(Base):
    __tablename__ = "TB_TR_RECEIVE"

    # Kita tambahkan ID agar setiap baris receive unik
    id = Column(Integer, primary_key=True, index=True)
    NO_FAKTUR = Column(String, ForeignKey("TB_TR_ORDER.NO_FAKTUR"))
    TGL_RECEIVE = Column(Date)
    PLU = Column(Integer, ForeignKey("TB_MS_PRODUK.PLU"))
    QTY = Column(Integer) # Ini adalah QTY_REC dari form
    HARGA_BELI = Column(Integer)
    TANGGAL_BUAT = Column(Date, default=func.now())