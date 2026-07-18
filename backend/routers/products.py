from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from models.product import Product
from middleware.auth import get_current_user

router = APIRouter(prefix="/api/products", tags=["货品管理"])


@router.get("")
def list_products(
    category: str = Query(None),
    status: str = Query(None),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    query = db.query(Product).filter(Product.store_id == (user.store_id or 1))
    if category:
        query = query.filter(Product.category == category)
    if status:
        query = query.filter(Product.status == status)
    products = query.all()
    return [
        {
            "id": p.id, "store_id": p.store_id, "sku": p.sku,
            "name": p.name, "category": p.category, "brand": p.brand,
            "price": p.price, "stock": p.stock, "monthly_sales": p.monthly_sales,
            "status": p.status, "days_without_sale": p.days_without_sale,
        }
        for p in products
    ]


@router.get("/stats")
def product_stats(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    products = db.query(Product).filter(Product.store_id == (user.store_id or 1)).all()
    return {
        "total_sku": len(products),
        "new_this_month": sum(1 for p in products if p.monthly_sales > 15),
        "slow_moving": sum(1 for p in products if p.status == "滞销"),
        "low_stock": sum(1 for p in products if p.stock < 10),
        "hot_items": sum(1 for p in products if p.status == "爆款"),
    }


@router.post("/{product_id}/promotion")
def set_promotion(product_id: int, data: dict, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    p = db.query(Product).filter(Product.id == product_id).first()
    if not p:
        raise HTTPException(status_code=404, detail="货品不存在")
    # In a real app, would update promotion fields
    return {"message": f"促销方案已设置", "product": p.name}
