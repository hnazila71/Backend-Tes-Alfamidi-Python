from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from ..models import product_model, koreksi_model
from ..schemas import koreksi_schema
from . import product_controller # Kita butuh fungsi get_product_by_plu

def create_koreksi(db: Session, koreksi: koreksi_schema.KoreksiCreate):
    # 1. Cari dulu produk yang mau dikoreksi
    db_product = product_controller.get_product_by_plu(db, plu=koreksi.PLU)
    
    # Jika produk tidak ditemukan, hentikan proses dengan error
    if not db_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produk dengan PLU {koreksi.PLU} tidak ditemukan."
        )

    # 2. Update stok di tabel master produk
    db_product.STOK = koreksi.STOK_BARU

    # 3. Buat catatan transaksi koreksi
    new_koreksi_record = koreksi_model.Koreksi(
        PLU=koreksi.PLU,
        QTY=koreksi.STOK_BARU, # QTY di tabel koreksi adalah stok baru
        TGL_KOREKSI=koreksi.TGL_KOREKSI
    )

    # Tambahkan kedua perubahan ke dalam sesi database
    db.add(db_product)
    db.add(new_koreksi_record)
    
    # Simpan semua perubahan secara permanen (transaksional)
    db.commit()
    
    # Refresh objek untuk mendapatkan data terbaru dari DB
    db.refresh(new_koreksi_record)

    return new_koreksi_record