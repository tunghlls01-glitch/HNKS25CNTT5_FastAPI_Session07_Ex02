"""
test 1: http200 ok hiển thị cập nhật thành công, mong muốn 404 not found, không dừng mà chỉ print nên chương trình vẫn chạy
test2: http200 ok hiển thị trạng thái không hợp lệ, mông muốn 400, lỗi nhưng vẫn trả về 200, không dùng HTTPException, Đồng thời dùng Magic Number
"""
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    lst = next((o for o in orders_db if o["id"] == order_id), None)
    if not lst:
        raise HTTPException(
            status_code=404,
            detail="order_id not found"
        )
    return {
        "message": "Lấy danh sách đặt hàng",
        "data": lst
    }
valid_status =(
    "PENDING", "SHIPPING", "DELIVERED"
)
@app.put("/orders/{order_id}/status",status_code=status.HTTP_200_OK)
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    if not order:
        raise HTTPException (
            status_code=404,
            detail="Order not found!"
        ) 
        
    if data.status not in valid_status:
        raise HTTPException(
            status_code=400,
            detail="Trạng thái không hợp lệ"
        )
        
    if order:
        order["status"] = data.status

    return {
        "message": "Cập nhật thành công", 
        "data": order
    }