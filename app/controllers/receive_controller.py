from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from ..models import product_model, order_model, receive_model
from ..schemas import receive_schema

def create_receive(db: Session, receive_data: receive_schema.ReceiveCreate):
    # Cek dulu apakah No Faktur Order ada di database
    order_check = db.query(order_model.Order).filter(
        order_model.Order.NO_FAKTUR == receive_data.NO_FAKTUR
    ).first()

    if not order_check:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No Faktur Order {receive_data.NO_FAKTUR} tidak ditemukan."
        )

    created_receives = []
    # Loop untuk setiap item barang yang diterima
    for item in receive_data.items:
        # 1. Update stok di tabel produk
        product_to_update = db.query(product_model.Product).filter(
            product_model.Product.PLU == item.PLU
        ).first()

        if product_to_update:
            product_to_update.STOK += item.QTY # Tambah stok
            db.add(product_to_update)

        # 2. Update status di tabel order menjadi 'T' (Telah diterima)
        order_to_update = db.query(order_model.Order).filter(
            order_model.Order.NO_FAKTUR == receive_data.NO_FAKTUR,
            order_model.Order.PLU == item.PLU
        ).first()
        
        if order_to_update:
            order_to_update.STATUS_REC = 'T'
            db.add(order_to_update)

        # 3. Buat catatan transaksi di tabel receive
        new_receive_record = receive_model.Receive(
            NO_FAKTUR=receive_data.NO_FAKTUR,
            TGL_RECEIVE=receive_data.TGL_RECEIVE,
            PLU=item.PLU,
            QTY=item.QTY,
            HARGA_BELI=item.HARGA_BELI
        )
        db.add(new_receive_record)
        created_receives.append(new_receive_record)

    # Simpan semua perubahan (update stok, update status, insert receive) dalam satu transaksi
    db.commit()

    # Refresh objek untuk mendapatkan data terbaru dari DB
    for rec in created_receives:
        db.refresh(rec)

    return created_receives