from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..controllers import product_controller
from ..schemas import product_schema

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

@router.post("/", response_model=product_schema.Product, status_code=201)
def create_new_product(product: product_schema.ProductCreate, db: Session = Depends(get_db)):
    return product_controller.create_product(db=db, product=product)

@router.get("/", response_model=List[product_schema.Product])
def read_all_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    products = product_controller.get_all_products(db, skip=skip, limit=limit)
    return products

@router.get("/{plu}", response_model=product_schema.Product)
def get_product_by_plu(plu: int, db: Session = Depends(get_db)):
    db_product = product_controller.get_product_by_plu(db, plu=plu)
    if db_product is None:
        raise HTTPException(status_code=404, detail=f"Produk dengan PLU {plu} tidak ditemukan")
    return db_product