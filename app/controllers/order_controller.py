import datetime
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

    # 2. Buat NO_FAKTUR yang unik untuk proses ini
    # Contoh format: ORD-YYYYMMDD-HHMMSS
    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    no_faktur = f"ORD-{timestamp}"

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


# Fungsi untuk mengambil semua item order berdasarkan NO_FAKTUR
def get_orders_by_no_faktur(db: Session, no_faktur: str):
    # Query ke database untuk mencari semua order dengan NO_FAKTUR yang cocok
    orders = db.query(order_model.Order).filter(order_model.Order.NO_FAKTUR == no_faktur).all()
    
    # Kita juga perlu mengambil deskripsi produk untuk ditampilkan di frontend
    # Ini adalah contoh join sederhana
    results = []
    for order in orders:
        product = db.query(product_model.Product).filter(product_model.Product.PLU == order.PLU).first()
        order_detail = {
            "NO_FAKTUR": order.NO_FAKTUR,
            "TGL_ORDER": order.TGL_ORDER,
            "PLU": order.PLU,
            "DESCP": product.DESCP if product else "N/A",
            "QTY": order.QTY,
            "HARGA": order.HARGA,
            "STATUS_REC": order.STATUS_REC
        }
        results.append(order_detail)
    return results

# ... (fungsi lain yang sudah ada)

# Fungsi untuk Laporan Order Barang
def get_all_orders(db: Session, skip: int = 0, limit: int = 100):
    orders = db.query(order_model.Order).offset(skip).limit(limit).all()
    
    results = []
    for order in orders:
        product = db.query(product_model.Product).filter(product_model.Product.PLU == order.PLU).first()
        order_report_item = {
            "NO_FAKTUR": order.NO_FAKTUR,
            "TGL_ORDER": order.TGL_ORDER,
            "PLU": order.PLU,
            "DESCP": product.DESCP if product else "N/A",
            "QTY": order.QTY,
            "HARGA": order.HARGA,
        }
        results.append(order_report_item)
    return results