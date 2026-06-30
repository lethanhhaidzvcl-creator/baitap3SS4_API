# ============================
# Họ và tên : Lê Thanh Hải
# Mã sinh viên: N25DTCN015
# Bài tập: [ Vận dụng chuyên sâu] API tìm kiếm và lọc dữ liệu danh sách sản phẩm
# ============================

from fastapi import FastAPI, HTTPException
from typing import Optional

app = FastAPI()

# Dữ liệu giả lập
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(
    keyword: Optional[str] = None,
    max_price: Optional[float] = None
):
    # Kiểm tra giá tối đa
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=400,
            detail="max_price không được âm"
        )

    result = products

    # Lọc theo tên sản phẩm (không phân biệt hoa thường)
    if keyword:
        result = [
            product
            for product in result
            if keyword.lower() in product["name"].lower()
        ]

    # Lọc theo giá
    if max_price is not None:
        result = [
            product
            for product in result
            if product["price"] <= max_price
        ]

    return result