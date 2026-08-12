from sqlalchemy.orm import Session, joinedload

from models.order import Order
from models.order_item import OrderItem
from models.product import Product


def create_order(db: Session, data):
    order_code = f"ORD{db.query(Order).count() + 1:03d}"

    try:
        order = Order(order_code=order_code, customer_name=data.customer_name, total_amount=0.0, status="PENDING")
        db.add(order)
        db.flush()

        total_amount = 0.0

        for item in data.items:
            product = db.get(Product, item.product_id)
            if not product:
                raise ValueError(f"Sản phẩm ID {item.product_id} không tồn tại")

            if product.stock_quantity < item.quantity:
                raise ValueError(f"Sản phẩm {product.product_code} không đủ tồn kho")

            unit_price = float(product.price)
            total_amount += unit_price * item.quantity
            product.stock_quantity -= item.quantity

            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=item.quantity,
                unit_price=unit_price,
            )
            db.add(order_item)

        order.total_amount = total_amount
        order.status = "COMPLETED"
        db.commit()
        db.refresh(order)
        return order
    except Exception:
        db.rollback()
        raise


def get_order(db: Session, order_id):
    return (
        db.query(Order)
        .options(joinedload(Order.items).joinedload(OrderItem.product))
        .filter(Order.id == order_id)
        .first()
    )


def serialize_order(order):
    return {
        "id": order.id,
        "order_code": order.order_code,
        "customer_name": order.customer_name,
        "total_amount": order.total_amount,
        "status": order.status,
        "items": [
            {
                "id": item.id,
                "product_id": item.product_id,
                "product_name": item.product.name,
                "quantity": item.quantity,
                "unit_price": item.unit_price,
            }
            for item in order.items
        ],
    }
