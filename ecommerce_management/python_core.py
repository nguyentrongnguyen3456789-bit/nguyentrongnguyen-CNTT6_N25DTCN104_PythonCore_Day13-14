import re


PRODUCT_CODE_PATTERN = re.compile(r"^[pP]\d{3}$")


def clean_and_validate_products(products):
    """
    Chuẩn hóa và validate sản phẩm theo yêu cầu đề bài.
    """
    result = []

    for product in products:
        if not isinstance(product, dict):
            continue

        product_code = str(product.get("product_code", "")).strip().upper()
        name = str(product.get("name", "")).strip()

        if not PRODUCT_CODE_PATTERN.fullmatch(product_code):
            continue

        if not name:
            continue

        try:
            price = float(product.get("price", 0))
            stock = int(product.get("stock", 0))
        except (TypeError, ValueError):
            continue

        if price <= 0:
            continue

        if stock < 0:
            continue

        cleaned_product = {
            **product,
            "product_code": product_code,
            "name": name,
            "price": price,
            "stock": stock,
        }
        result.append(cleaned_product)

    return result


def binary_search_product(products, target_code):
    """
    Tìm sản phẩm theo product_code bằng Binary Search.
    """
    left = 0
    right = len(products) - 1

    while left <= right:
        middle = (left + right) // 2
        current_code = str(products[middle].get("product_code", "")).strip().upper()

        if current_code == target_code:
            return products[middle]

        if current_code < target_code:
            left = middle + 1
        else:
            right = middle - 1

    return None


def sort_products_by_price_desc(products):
    """
    Sắp xếp danh sách sản phẩm theo giá bán giảm dần bằng Merge Sort.
    """
    if len(products) <= 1:
        return products[:]

    middle = len(products) // 2
    left = sort_products_by_price_desc(products[:middle])
    right = sort_products_by_price_desc(products[middle:])

    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i].get("price", 0) >= right[j].get("price", 0):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged


def analyze_order_stats(orders):
    """
    Tính tổng doanh thu từ các đơn COMPLETED và tìm đơn có giá trị lớn nhất.
    """
    completed_orders = [order for order in orders if str(order.get("status", "")).upper() == "COMPLETED"]

    total_revenue = 0
    max_order = None

    for order in completed_orders:
        amount = float(order.get("amount", 0))
        total_revenue += amount

        if max_order is None or amount > float(max_order.get("amount", 0)):
            max_order = order

    return {
        "total_revenue": total_revenue,
        "max_order": max_order,
    }


clean_products = clean_and_validate_products
binary_search = binary_search_product
merge_sort = sort_products_by_price_desc
revenue_statistics = analyze_order_stats
