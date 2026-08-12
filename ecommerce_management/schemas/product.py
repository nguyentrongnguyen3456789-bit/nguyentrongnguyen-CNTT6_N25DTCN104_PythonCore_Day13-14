from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    product_code: str = Field(min_length=4, max_length=10, pattern=r"^[pP]\d{3}$")
    name: str = Field(min_length=2, max_length=100)
    price: float = Field(gt=0)
    stock_quantity: int = Field(ge=0)
    category_id: int = Field(gt=0)


class ProductUpdate(BaseModel):
    price: float | None = Field(default=None, gt=0)
    stock_quantity: int | None = Field(default=None, ge=0)


class ProductResponse(BaseModel):
    id: int
    product_code: str
    name: str
    price: float
    stock_quantity: int
    category_id: int

    model_config = {"from_attributes": True}
