from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel


app = FastAPI()


PENDING = "PENDING"
SHIPPING = "SHIPPING"
DELIVERED = "DELIVERED"
VALID_STATUSES = {PENDING, SHIPPING, DELIVERED}


orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": PENDING},
    {"id": 2, "customer_name": "Tran Thi B", "status": SHIPPING}
]


class StatusUpdate(BaseModel):
    status: str


def find_order_by_id(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Order not found"
    )


@app.get("/orders/{order_id}", tags=["Orders"])
def get_order(order_id: int):
    return {
        "status": "success",
        "message": "Lay don hang thanh cong",
        "data": find_order_by_id(order_id)
    }


@app.put("/orders/{order_id}/status", tags=["Orders"])
def update_order_status(order_id: int, data: StatusUpdate):
    order = find_order_by_id(order_id)

    if data.status not in VALID_STATUSES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Trang thai khong hop le"
        )

    order["status"] = data.status

    return {
        "statusCode": status.HTTP_200_OK,
        "message": "Cap nhat thanh cong",
        "data": order
    }