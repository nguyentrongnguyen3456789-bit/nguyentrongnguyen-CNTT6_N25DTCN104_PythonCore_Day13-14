from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.category import Category
from models.product import Product

router = APIRouter(prefix="/categories", tags=["Categories"])


def response(status_code, message, data=None, error=None):
    return {"statusCode": status_code, "error": error, "message": message, "data": data}


@router.get("", include_in_schema=False)
@router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    category = db.get(Category, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Không tìm thấy category")

    product = db.query(Product).filter(Product.category_id == category_id).first()
    if product:
        raise HTTPException(status_code=400, detail="Không thể xóa category vì đang có sản phẩm")

    db.delete(category)
    db.commit()
    return response(200, "Xóa category thành công", {"id": category_id})
