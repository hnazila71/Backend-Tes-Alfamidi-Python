from sqlalchemy import Column, Integer, Date, func, ForeignKey
from ..database import Base

class Koreksi(Base):
    __tablename__ = "TB_TR_KOREKSI"

    # Kita tambahkan ID sebagai primary key untuk best practice
    id = Column(Integer, primary_key=True, index=True)
    # PLU adalah foreign key ke tabel produk
    PLU = Column(Integer, ForeignKey("TB_MS_PRODUK.PLU"))
    # QTY di sini kita artikan sebagai stok baru setelah koreksi
    QTY = Column(Integer)
    TGL_KOREKSI = Column(Date)
    TANGGAL_BUAT = Column(Date, default=func.now())