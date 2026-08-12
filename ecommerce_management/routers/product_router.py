from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from database import get_db
from schemas.product import ProductCreate, ProductUpdate, ProductResponse
from services.product_service import list_products, create_product, update_product

router = APIRouter(prefix="/products", tags=["Products"])


def response(status_code, message, data=None, error=None):
    return {"statusCode": status_code, "error": error, "message": message, "data": data}


@router.get("", include_in_schema=False)
@router.get("/")
def get_products(category_id: int | None = Query(default=None), search: str | None = Query(default=None), db: Session = Depends(get_db)):
    products = list_products(db, category_id=category_id, search=search)
    data = [ProductResponse.model_validate(product).model_dump() for product in products]
    return response(200, "Lấy danh sách sản phẩm thành công", data)


@router.post("", include_in_schema=False)
@router.post("/")
def post_product(data: ProductCreate, db: Session = Depends(get_db)):
    try:
        product = create_product(db, data)
        return response(201, "Tạo sản phẩm thành công", ProductResponse.model_validate(product).model_dump())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/{product_id}")
def put_product(product_id: int, data: ProductUpdate, db: Session = Depends(get_db)):
    try:
        product = update_product(db, product_id, data)
        return response(200, "Cập nhật sản phẩm thành công", ProductResponse.model_validate(product).model_dump())
    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
