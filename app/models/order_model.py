from sqlalchemy import Column, Integer, String, Date, func, ForeignKey
from ..database import Base

class Receive(Base):
    __tablename__ = "TB_TR_RECEIVE"

    id = Column(Integer, primary_key=True, index=True)
    # The ForeignKey constraint is removed from this line
    NO_FAKTUR = Column(String, index=True) 
    TGL_RECEIVE = Column(Date)
    PLU = Column(Integer, ForeignKey("TB_MS_PRODUK.PLU"))
    QTY = Column(Integer)
    HARGA_BELI = Column(Integer)
    TANGGAL_BUAT = Column(Date, default=func.now())