import datetime
import uuid
from sqlalchemy.orm import Session

from ..models import product_model, order_model
from ..schemas import order_schema

def process_order(db: Session, order_data: order_schema.OrderProcess):
    # 1. Tentukan produk mana saja yang perlu diorder
    products_to_order = db.query(product_model.Product).filter(
        product_model.Product.STOK < product_model.Product.MIN_STOK,
        product_model.Product.TAG_PRODUK.in_(['F', 'B']) # Tag aktif
    ).all()

    # Jika tidak ada produk yang perlu diorder, kembalikan list kosong
    if not products_to_order:
        return []

    # 2. Buat NO_FAKTUR yang unik menggunakan UUID untuk menghindari duplikat
    # Format: ORD-YYYYMMDD-UUID
    timestamp = datetime.datetime.now().strftime("%Y%m%d")
    unique_id = str(uuid.uuid4())[:8]  # Ambil 8 karakter pertama dari UUID
    no_faktur = f"ORD-{timestamp}-{unique_id}"

    new_orders = []
    # 3. Loop setiap produk dan buat record order-nya
    for product in products_to_order:
        # Hitung jumlah yang harus diorder agar stok mencapai maksimal
        qty_to_order = product.MAX_STOK - product.STOK

        # Pastikan kita tidak mengorder 0 atau kurang
        if qty_to_order <= 0:
            continue

        new_order_item = order_model.Order(
            NO_FAKTUR=no_faktur,
            TGL_ORDER=order_data.TGL_ORDER,
            PLU=product.PLU,
            QTY=qty_to_order,
            HARGA=product.HARGA_BELI # Harga order diambil dari harga beli produk
        )
        db.add(new_order_item)
        new_orders.append(new_order_item)

    # 4. Simpan semua order baru ke database
    db.commit()

    # Refresh setiap objek untuk mendapatkan data terbaru dari DB
    for order in new_orders:
        db.refresh(order)

    return new_orders