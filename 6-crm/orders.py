# бизнес логика закаов
from typing import TypedDict, Optional
from datetime import datetime

STATUS = {
    "new": "new",
    "in_progress": "in_progress",
    "done": "done",
    "cancelled": "cancelled"
}

orders_list = []


class Order(TypedDict):
    id: int
    title: str
    amount: float
    email: str
    status: str
    tags: set[str]
    created_at: Optional[str]
    due: Optional[str]
    closed_at: Optional[str]

def create_order(title: str, amount: float, email: str, tags: Optional[set[str]] = None, due: Optional[str] = None) -> Order:
    order_id = len(orders_list) + 1
    created_at = datetime.now()
    order = Order()
    order["id"] = order_id
    order["title"] = title
    order["amount"] = amount
    order["email"] = email
    order["status"] = STATUS["new"]
    order["created_at"] = created_at
    order["tags"] = tags
    order["due"] = due
    order["closed_at"] = None
    orders_list.append(order)
    return order

def list_orders() -> list[Order]:
        copy_list = orders_list[:]
        return copy_list

def edit_order(order_id: int, **fields) -> Optional[Order]:
    order = [order for order in orders_list if order["id"] == order_id][0]
    if not fields:
         return order
    if order is None:
         return
    

    for field in fields.items():
         if field[0] in order:
            if field[0] != "id":
                order[field[0]] = field[1]
    return order


def remove_order(order_id: int):
    return [order for order in orders_list if order["id"] != order_id]

