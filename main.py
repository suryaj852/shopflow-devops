from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import subprocess

app = FastAPI()
user_input = "dir"
subprocess.call(user_input, shell=True)
orders = {}
next_order_id = 1001


class OrderRequest(BaseModel):
    customer_name: str
    product: str
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)


@app.get("/")
def home():
    return {
        "message": "Welcome to ShopFlow"
    }


@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "service": "ShopFlow Order Service"
    }


@app.post("/orders")
def create_order(order: OrderRequest):
    global next_order_id

    order_id = next_order_id
    next_order_id += 1

    new_order = {
        "order_id": order_id,
        "customer_name": order.customer_name,
        "product": order.product,
        "quantity": order.quantity,
        "price": order.price,
        "status": "CREATED"
    }

    orders[order_id] = new_order

    return new_order


@app.get("/orders")
def get_all_orders():
    return list(orders.values())


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    if order_id not in orders:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return orders[order_id]

@app.patch("/orders/{order_id}/cancel")
def cancel_order(order_id: int):

    if order_id not in orders:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    orders[order_id]["status"] = "CANCELLED"

    return orders[order_id]