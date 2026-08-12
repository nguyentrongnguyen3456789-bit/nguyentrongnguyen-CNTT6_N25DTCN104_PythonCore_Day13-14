from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.order import OrderCreate
from services.order_service import create_order, get_order, serialize_order

router = APIRouter(prefix="/orders", tags=["Orders"])


def response(status_code, message, data=None, error=None):
    return {"statusCode": status_code, "error": error, "message": message, "data": data}


@router.post("", include_in_schema=False)
@router.post("/")
def post_order(data: OrderCreate, db: Session = Depends(get_db)):
    try:
        order = create_order(db, data)
        return response(201, "Tạo đơn hàng thành công", serialize_order(order))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("", include_in_schema=False)
@router.get("/{order_id}")
def get_order_detail(order_id: int, db: Session = Depends(get_db)):
    order = get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Không tìm thấy đơn hàng")
    return response(200, "Lấy chi tiết đơn hàng thành công", serialize_order(order))
