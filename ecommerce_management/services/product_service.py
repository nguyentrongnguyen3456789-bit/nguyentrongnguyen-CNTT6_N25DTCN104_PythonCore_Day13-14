from sqlalchemy.orm import Session

from models.category import Category
from models.product import Product


def list_products(db: Session, category_id=None, search=None):
    query = db.query(Product)

    if category_id is not None:
        query = query.filter(Product.category_id == category_id)

    if search:
        query = query.filter(Product.name.contains(search))

    return query.all()


def create_product(db: Session, data):
    existing_product = (
        db.query(Product)
        .filter(Product.product_code == data.product_code)
        .first()
    )

    if existing_product:
        raise ValueError("Mã sản phẩm đã tồn tại")

    category = db.get(Category, data.category_id)

    if not category:
        raise ValueError("Category không tồn tại")

    product = Product(
        product_code=data.product_code,
        name=data.name,
        price=data.price,
        stock_quantity=data.stock_quantity,
        category_id=data.category_id,
    )

    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def update_product(db: Session, product_id, data):
    product = db.get(Product, product_id)

    if not product:
        raise LookupError("Không tìm thấy sản phẩm")

    values = data.model_dump(exclude_unset=True)

    for key, value in values.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)
    return product
