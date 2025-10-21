from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from ..models import product_model
from ..schemas import product_schema

# Fungsi untuk mengambil satu produk berdasarkan PLU
def get_product_by_plu(db: Session, plu: int):
    # Query ke database untuk mencari produk dengan PLU yang cocok
    return db.query(product_model.Product).filter(product_model.Product.PLU == plu).first()

def get_all_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(product_model.Product).offset(skip).limit(limit).all()
    
# Fungsi untuk membuat produk baru
def create_product(db: Session, product: product_schema.ProductCreate):
    # Cek dulu apakah produk dengan PLU yang sama sudah ada
    db_product = get_product_by_plu(db, plu=product.PLU)
    if db_product:
        # Jika sudah ada, lemparkan error HTTP 400
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Produk dengan PLU {product.PLU} sudah terdaftar."
        )

    # Buat objek model SQLAlchemy dari data schema yang diterima
    new_product = product_model.Product(**product.model_dump())

    # Tambahkan objek baru ke sesi database
    db.add(new_product)
    # Simpan perubahan secara permanen ke database
    db.commit()
    # Refresh objek untuk mendapatkan data terbaru dari database (seperti TANGGAL_BUAT)
    db.refresh(new_product)

    return new_product