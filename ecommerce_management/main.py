from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from database import (
    Base,
    engine
)

# Import Models để SQLAlchemy
# nhận diện đầy đủ các bảng
from models import (
    Category,
    Product,
    Order,
    OrderItem
)

from routers.product_router import (
    router as product_router
)

from routers.order_router import (
    router as order_router
)

from routers.category_router import (
    router as category_router
)

app = FastAPI(
    title="Ecommerce Management API"
)


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "error": exc.detail,
            "message": "Yêu cầu không thành công",
            "data": None,
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "statusCode": 422,
            "error": "Validation error",
            "message": "Dữ liệu đầu vào không hợp lệ",
            "data": None,
        },
    )

# Tạo bảng nếu chưa tồn tại trong MySQL.
Base.metadata.create_all(bind=engine, checkfirst=True)

# Đăng ký Router
app.include_router(
    product_router
)

app.include_router(
    order_router
)

app.include_router(
    category_router
)


@app.get("/")
def root():

    return {

        "statusCode": 200,

        "error": None,

        "message":
            "Ecommerce Management API",

        "data": None
    }
