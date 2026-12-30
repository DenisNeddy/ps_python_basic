# бизнес логика закаов
from typing import TypedDict, Optional
from datetime import datetime
from storage import save, load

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
    order_id = max((o["id"] for o in orders_list), default=0) + 1
    created_at = datetime.now().isoformat()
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
    save(orders_list)
    return order

def list_orders() -> list[Order]:
        copy_list = load("storage.json")
        return copy_list

def edit_order(order_id: int, **fields) -> Optional[Order]:
    order = next((order for order in orders_list if order["id"] == order_id), None)
    if order is None:
         return None
    fields.pop("id", None)
    unknown = fields.keys() - order.keys()
    if unknown:
         raise ValueError(f"Неизвестные поля: {', '.join(sorted(unknown))}")
    if "status" in fields and fields["status"] not in STATUS:
         raise ValueError (
            f"Недопустимый статус: {fields['status']}. Допустимые: {', '.join(STATUS)}"
        )
    order.update(fields)

    if "status" in fields:
        if order["status"] in (STATUS["done"], STATUS["cancelled"]):
            order["closed_at"] = datetime.now().isoformat()
        else:
             order["closed_at"] = None
    save(orders_list)
    return order


def remove_order(order_id: int) -> bool:
    for i, order in enumerate(orders_list):
         if order["id"] == order_id:
              del orders_list[i]
              save(orders_list)
              return True
    return False 

