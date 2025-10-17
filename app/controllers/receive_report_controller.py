from sqlalchemy.orm import Session
from ..models import receive_model, order_model, product_model

def get_all_receives(db: Session, skip: int = 0, limit: int = 100):
    receives = db.query(receive_model.Receive).offset(skip).limit(limit).all()

    results = []
    for receive in receives:
        order = db.query(order_model.Order).filter(
            order_model.Order.NO_FAKTUR == receive.NO_FAKTUR,
            order_model.Order.PLU == receive.PLU
        ).first()
        product = db.query(product_model.Product).filter(product_model.Product.PLU == receive.PLU).first()

        report_item = {
            "NO_FAKTUR": receive.NO_FAKTUR,
            "TGL_ORDER": order.TGL_ORDER if order else None,
            "TGL_RECEIVE": receive.TGL_RECEIVE,
            "PLU": receive.PLU,
            "DESCP": product.DESCP if product else "N/A",
            "QTY_ORDER": order.QTY if order else 0,
            "QTY_REC": receive.QTY,
            "HARGA_BELI": receive.HARGA_BELI,
        }
        results.append(report_item)
    return results